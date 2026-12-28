"""Run with: python3 -m unittest discover tests"""
import os, re, subprocess, sys, tempfile, unittest
from pathlib import Path

CLI = Path(__file__).resolve().parent.parent / "joo_cli.py"


class OneShot(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.home.cleanup()

    def joo(self, *args):
        env = {**os.environ, "HOME": self.home.name}
        p = subprocess.run([sys.executable, str(CLI), *args], env=env, text=True,
                           capture_output=True, timeout=30, stdin=subprocess.DEVNULL)
        return p.returncode, re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", p.stdout + p.stderr)

    def test_version(self):
        self.assertEqual(self.joo("--version"), (0, "JooCLI 5.1\n"))

    def test_one_command_prints_no_banner(self):
        self.assertNotIn("Smart Terminal Assistant", self.joo(":b64 hi")[1])

    def test_exit_code_is_kept(self):
        self.assertEqual(self.joo("exit_code_test() { return 7; }; exit_code_test")[0], 7)

    def test_hash_accepts_both_orders(self):
        digest = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        for line in (":hash abc", ":hash abc sha256", ":hash sha256 abc"):
            self.assertIn(digest, self.joo(line)[1])

    def test_a_host_cannot_run_shell_code(self):
        marker = Path(self.home.name) / "owned"
        for cmd in (f":dns x;touch${{IFS}}{marker}", f":docker logs x;touch${{IFS}}{marker}",
                    f":k8s logs x;touch${{IFS}}{marker}", f":net scan x; touch {marker}",
                    f":docker inspect x; touch {marker}", f":k8s pods x;touch${{IFS}}{marker}"):
            self.joo(cmd)
            self.assertFalse(marker.exists(), cmd)

    def test_known_errors(self):
        for err in ("CrashLoopBackOff", "address already in use", "no space left on device"):
            self.assertIn("Fix:", self.joo(f":fix {err}")[1])

    def test_secrets_are_masked(self):
        code = ("import importlib.util as u;s=u.spec_from_file_location('j',%r);m=u.module_from_spec(s);"
                "s.loader.exec_module(m);print(m.mask_env('DB_PASSWORD=x1'),"
                "m.mask_env('URL=postgres://u:x1@db/a'),m.mask_env('PORT=80'))" % str(CLI))
        out = subprocess.run([sys.executable, "-c", code], text=True, capture_output=True,
                             env={**os.environ, "HOME": self.home.name}).stdout
        self.assertEqual(out.strip(), "DB_PASSWORD=*** URL=postgres://u:***@db/a PORT=80")


if __name__ == "__main__":
    unittest.main()
