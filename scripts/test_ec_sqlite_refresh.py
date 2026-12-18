#!/usr/bin/env python3
"""Verify that the EC geometry CLI replaces SQLite banks only on success."""

from contextlib import closing
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from pygemc import GConfiguration, GMaterial, GMirror, GVolume
from pygemc.api.gconfiguration import get_arguments


GEOMETRY_SOURCE = Path(__file__).resolve().parents[1] / "geometry_src"
BUILD_WITH_TEST_COATJAVA = """
import runpy
import sqlite3
import sys
from contextlib import closing
from unittest.mock import patch

_, mode, script, *args = sys.argv
sys.argv = [script, *args]
from coatjava import CoatjavaVolume

def fake_generate_volumes(ec_dir, variation, run_number):
    if mode == "late-failure" and run_number == 3029:
        raise RuntimeError("test coatjava failed on second run")
    if mode == "other-writer" and run_number == 3029:
        destination = args[args.index("-sql") + 1]
        with closing(sqlite3.connect(destination)) as db, db:
            before = db.execute("SELECT name FROM geometry WHERE system='ec' ORDER BY run").fetchall()
            assert before == [("old_ec_11",), ("old_ec_99",)], before
            db.execute("UPDATE geometry SET name='new_ft_11' WHERE system='ft'")
    return [CoatjavaVolume(
        "ec_s1", "root", "0*cm, 0*cm, 0*cm", "0*deg, 0*deg, 0*deg",
        "Box", "1*cm, 1*cm, 1*cm",
    )]

with patch("coatjava.generate_volumes", side_effect=fake_generate_volumes):
    runpy.run_path(script, run_name="__main__")
"""


class EcSqliteRefresh(unittest.TestCase):
    def setUp(self):
        work = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.geometry = work / "geometry_src"
        shutil.copytree(GEOMETRY_SOURCE / "ec", self.geometry / "ec",
                        ignore=shutil.ignore_patterns("__pycache__", "*.txt", "plugin"))
        shutil.copy(GEOMETRY_SOURCE / "clas12_common.py", self.geometry)
        self.database = work / "clas12.db"

    def seed(self):
        args = get_arguments(["-sql", str(self.database)])
        configuration = GConfiguration("clas12", "ec", args=args)
        with closing(configuration.sqlitedb):
            for system, run in (("ec", 11), ("ec", 99), ("ft", 11)):
                configuration.system = system
                configuration.runno = run
                volume = GVolume(f"old_{system}_{run}")
                volume.make_box(1, 1, 1)
                volume.material = "G4_AIR"
                volume.publish_passive(configuration)
                material = GMaterial(f"old_{system}_{run}")
                material.density = 1
                material.addNAtoms("C", 1)
                material.addNAtoms("H", 1)
                material.publish(configuration)
                mirror = GMirror(f"old_{system}_{run}")
                mirror.type = "dielectric_dielectric"
                mirror.finish = "polished"
                mirror.model = "unified"
                mirror.border = "SkinSurface"
                mirror.matOptProps = material.name
                mirror.publish(configuration)

    def refresh(self, mode="success"):
        script = self.geometry / "ec" / "ec.py"
        extra = [] if mode == "missing-dependency" else ["-c", BUILD_WITH_TEST_COATJAVA, mode]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        python_paths = [str(script.parent), str(self.geometry), env.get("PYTHONPATH")]
        env["PYTHONPATH"] = os.pathsep.join(path for path in python_paths if path)
        return subprocess.run(
            [sys.executable, *extra, str(script), "-f", "sqlite", "-sql", str(self.database)],
            cwd=self.geometry, env=env, capture_output=True, text=True, timeout=15,
        )

    def snapshot(self):
        with closing(sqlite3.connect(self.database)) as database:
            return {
                table: database.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
                for table in ("geometry", "materials", "mirrors")
            }

    def test_missing_coatjava_leaves_existing_banks_intact(self):
        self.seed()
        before = self.snapshot()
        result = self.refresh("missing-dependency")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("coatjava is missing or incomplete", result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_failed_second_run_leaves_existing_banks_intact(self):
        self.seed()
        before = self.snapshot()
        result = self.refresh("late-failure")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("test coatjava failed on second run", result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_failed_destination_insert_rolls_back_all_banks(self):
        self.seed()
        with closing(sqlite3.connect(self.database)) as database, database:
            database.execute("""
                CREATE TRIGGER reject_new_ec_material BEFORE INSERT ON materials
                WHEN NEW.system='ec'
                BEGIN SELECT RAISE(ABORT, 'test insert rejection'); END
            """)
        before = self.snapshot()
        result = self.refresh()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("test insert rejection", result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_success_replaces_only_requested_detector(self):
        self.seed()
        unrelated = [("ft", 11, "old_ft_11")]
        self.assert_complete_refresh(unrelated)
        with closing(sqlite3.connect(self.database)) as database:
            self.assertEqual(database.execute("SELECT system, run, name FROM mirrors").fetchall(),
                             unrelated)

    def test_success_creates_first_database(self):
        self.assert_complete_refresh([])

    def test_success_preserves_write_made_during_generation(self):
        self.seed()
        result = self.refresh("other-writer")
        self.assertEqual(result.returncode, 0, result.stderr)
        with closing(sqlite3.connect(self.database)) as database:
            self.assertEqual(database.execute(
                "SELECT system, run, name FROM geometry ORDER BY system, run"
            ).fetchall(), [
                ("ec", 11, "ec_s1"), ("ec", 3029, "ec_s1"), ("ft", 11, "new_ft_11"),
            ])

    def test_success_initializes_empty_tables_in_existing_database(self):
        with closing(sqlite3.connect(self.database)) as database, database:
            for table in ("geometry", "materials", "mirrors"):
                database.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
        self.assert_complete_refresh([])

    def test_failed_first_build_does_not_publish_database(self):
        result = self.refresh("late-failure")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("test coatjava failed on second run", result.stderr)
        self.assertFalse(self.database.exists())

    def assert_complete_refresh(self, unrelated):
        result = self.refresh()
        self.assertEqual(result.returncode, 0, result.stderr)
        with closing(sqlite3.connect(self.database)) as database:
            for table, new_names in (("geometry", ("ec_s1",)), ("materials", ("LastaFoam", "scintillator"))):
                rows = database.execute(
                    f"SELECT system, run, name FROM {table} WHERE variation='default' ORDER BY system, run, name"
                ).fetchall()
                wanted = [("ec", run, name) for run in (11, 3029) for name in new_names]
                self.assertEqual(rows, wanted + unrelated)


if __name__ == "__main__":
    unittest.main()
