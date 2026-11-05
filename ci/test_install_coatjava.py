"""Exercise installer state transitions without cloning, downloads, or Maven."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


INSTALLER = Path(__file__).resolve().parents[1] / "geometry_src/install_coatjava.sh"


class CoatjavaInstallerTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.geometry = self.root / "geometry_src"
        self.geometry.mkdir()
        self.script = self.geometry / INSTALLER.name
        shutil.copy2(INSTALLER, self.script)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.operations = self.root / "operations"
        self.env = dict(os.environ, PATH=f"{self.bin}:{os.environ['PATH']}",
                        COATJAVA_TEST_LOG=str(self.operations),
                        COATJAVA_TEST_MAVEN_OPTS=str(self.root / "maven-options"))
        for name in ("MAVEN_OPTS", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS"):
            self.env.pop(name, None)
        self.stub("uname", "#!/bin/sh\necho Linux\n")
        self.stub("mvn", "#!/bin/sh\necho 'Java version: 27.0.1, vendor: fixture'\n")
        self.stub("git", """#!/bin/sh
echo clone >> "$COATJAVA_TEST_LOG"
for argument do destination="$argument"; done
mkdir -p "$destination"
if [ "${COATJAVA_TEST_PROJECT_TRUST:-0}" = 1 ]; then
    mkdir -p "$destination/.mvn"
    echo '-Djavax.net.ssl.trustStore=/project/truststore' > "$destination/.mvn/jvm.config"
fi
cat > "$destination/build-coatjava.sh" <<'BUILD'
#!/bin/sh
printf '%s' "${MAVEN_OPTS-}" > "$COATJAVA_TEST_MAVEN_OPTS"
if [ "${COATJAVA_TEST_FAIL:-0}" = 1 ]; then exit 1; fi
mkdir -p coatjava/lib/clas
if [ "${COATJAVA_TEST_NO_JAR:-0}" != 1 ]; then
    echo fixture > coatjava/lib/clas/coat-libs-fixture.jar
fi
BUILD
chmod +x "$destination/build-coatjava.sh"
""")
        self.stub("curl", "#!/bin/sh\necho '{\"tag_name\":\"fixture\"}'\n")
        self.stub("jq", "#!/bin/sh\ncat >/dev/null\necho fixture\n")

    def stub(self, name, content):
        path = self.bin / name
        path.write_text(content)
        path.chmod(0o755)

    def run_installer(self, *arguments):
        return subprocess.run(["/bin/bash", str(self.script), *arguments], env=self.env,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=10)

    def add_installation(self):
        jar = self.geometry / "coatjava/lib/clas/coat-libs-installed.jar"
        jar.parent.mkdir(parents=True)
        jar.write_text("existing installation")
        return jar

    def test_fresh_installation(self):
        result = self.run_installer("-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertTrue((self.geometry / "coatjava/lib/clas/coat-libs-fixture.jar").is_file())

    def test_existing_installation_is_preserved(self):
        jar = self.add_installation()
        result = self.run_installer("-l")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual(jar.read_text(), "existing installation")
        self.assertFalse(self.operations.exists())

    def test_incomplete_installation_requires_explicit_reset(self):
        source = self.geometry / "coatjava_src"
        source.mkdir()
        marker = source / "keep"
        marker.touch()
        result = self.run_installer("-l")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("incomplete Coatjava installation", result.stdout)
        self.assertTrue(marker.exists())
        self.assertFalse(self.operations.exists())

    def test_reset_without_top_level_jars(self):
        jar = self.add_installation()
        result = self.run_installer("-r", "-l")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertFalse(jar.exists())
        self.assertTrue((self.geometry / "coatjava/lib/clas/coat-libs-fixture.jar").exists())

    def test_reset_removes_existing_artifacts(self):
        self.add_installation()
        artifacts = [self.geometry / name for name in ("coat-old.jar", "jcsg-old.jar", "vecmath-old.jar")]
        for path in artifacts:
            path.touch()
        result = self.run_installer("-r", "-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertTrue(all(not path.exists() for path in artifacts))

    def test_failed_build_is_not_reported_as_installed_on_retry(self):
        self.env["COATJAVA_TEST_FAIL"] = "1"
        result = self.run_installer("-t", "fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("coatjava build failed", result.stdout)
        result = self.run_installer("-l")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("incomplete Coatjava installation", result.stdout)
        self.assertEqual(self.operations.read_text(), "clone\n")

    def test_successful_build_without_jar_is_rejected(self):
        self.env["COATJAVA_TEST_NO_JAR"] = "1"
        result = self.run_installer("-t", "fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("produced no coat-libs JAR", result.stdout)
        self.assertFalse((self.geometry / "coatjava").exists())

    def test_macos_uses_system_roots_on_supported_java(self):
        self.stub("uname", "#!/bin/sh\necho Darwin\n")
        self.env["MAVEN_OPTS"] = "-Xmx2g"
        result = self.run_installer("-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        options = (self.root / "maven-options").read_text()
        self.assertIn("-Xmx2g", options)
        self.assertIn("-Djavax.net.ssl.trustStoreType=KeychainStore-ROOT", options)
        self.assertIn("-Djavax.net.ssl.trustStore=NONE", options)

    def test_explicit_trust_settings_are_preserved(self):
        self.stub("uname", "#!/bin/sh\necho Darwin\n")
        for name in ("MAVEN_OPTS", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS"):
            with self.subTest(variable=name):
                for key in ("MAVEN_OPTS", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS"):
                    self.env.pop(key, None)
                self.env[name] = "-Djavax.net.ssl.trustStore=/custom/truststore"
                result = self.run_installer("-r", "-t", "fixture")
                self.assertEqual(result.returncode, 0, result.stdout)
                self.assertEqual((self.root / "maven-options").read_text(), self.env.get("MAVEN_OPTS", ""))

    def test_older_java_keeps_its_default_trust_store(self):
        self.stub("uname", "#!/bin/sh\necho Darwin\n")
        self.stub("mvn", "#!/bin/sh\necho 'Java version: 21.0.1, vendor: fixture'\n")
        result = self.run_installer("-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual((self.root / "maven-options").read_text(), "")

    def test_project_trust_settings_are_preserved(self):
        self.stub("uname", "#!/bin/sh\necho Darwin\n")
        self.env["COATJAVA_TEST_PROJECT_TRUST"] = "1"
        result = self.run_installer("-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual((self.root / "maven-options").read_text(), "")

    def test_linux_keeps_its_default_trust_store(self):
        result = self.run_installer("-t", "fixture")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual((self.root / "maven-options").read_text(), "")


if __name__ == "__main__":
    unittest.main()
