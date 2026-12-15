"""Check rigid rotation through GEMC and the cMag binary-map reader."""

import math
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile


def main():
    gemc, plugins = (Path(arg).resolve() for arg in sys.argv[1:])
    with tempfile.TemporaryDirectory(prefix="clas12-map-rotation-") as directory:
        work = Path(directory)
        # cMag header: cylindrical grid and field, centimeters, degrees, kilogauss.
        # The finite solenoid has radius 1 cm and Bz = 5*z kG from z=0 to 4 cm.
        header = struct.pack("<6IffIffIffI5I", 0xCED, 0, 0, 0, 0, 0,
                             0, 0, 1, 0, 1, 2, 0, 4, 2, 0, 0, 0, 0, 0)
        (work / "solenoid.dat").write_bytes(header + struct.pack("<12f", *([0, 0, 0, 0, 0, 20] * 2)))
        (work / "points.txt").write_text(
            "10.5*cm 20.25*cm 5*cm\n"
            "8*cm 20.25*cm 3.5*cm\n"
            "7*cm 20.25*cm 3.5*cm\n"
            "10.25*cm 22*cm 3.5*cm\n"
        )
        (work / "probe.yaml").write_text("gfields:\n" + "".join(
            f"""  - name: {name}
    type: clas12-cmag
    solenoid: solenoid
    dir: .
    vx: 10*cm
    vy: 20*cm
    vz: 3*cm
    rx: {rx}*deg
    ry: {ry}*deg
"""
            for name, rx, ry in (("control", 0, 0), ("single", 0, 90), ("compound", 90, 90))
        ))
        result = subprocess.run(
            [str(gemc), "probe.yaml", "-fieldMapPoints=points.txt", f"-plugin_path={plugins}"],
            cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", errors="replace", timeout=45,
        )
    if result.returncode != 0:
        raise AssertionError(f"GEMC exited with status {result.returncode}:\n{result.stdout}")

    observed = {}
    for line in result.stdout.splitlines():
        match = re.match(r"^field=(\w+) source=points\.txt:(\d+) ", line)
        if match:
            observed[match[1], int(match[2])] = tuple(
                float(value) * {"T": 1.0, "kG": 1e-1, "G": 1e-4}[unit]
                for value, unit in re.findall(r"B[xyz]=([-+\d.eE]+) (\w+)", line)
            )
    expected = {
        ("control", 1): (0, 0, 1),
        ("control", 2): (0, 0, 0),
        ("single", 1): (0, 0, 0),
        ("single", 2): (-1, 0, 0),
        ("single", 3): (-1.5, 0, 0),
        ("compound", 4): (0, 1, 0),
    }
    for key, want in expected.items():
        got = observed.get(key, ())
        if len(got) != 3 or not all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(got, want)):
            raise AssertionError(f"{key}: expected {want} T, got {got} T\n{result.stdout}")
    print(f"{len(expected)}/{len(expected)} binary map field queries passed")


if __name__ == "__main__":
    main()
