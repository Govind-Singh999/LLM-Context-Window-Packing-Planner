import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'window': 10, 'reserved': 2, 'chunks': [{'id': 'a', 'tokens': 6}, {'id': 'b', 'tokens': 3}, {'id': 'c', 'tokens': 2}]}), {'included': ['a', 'c'], 'skipped': ['b'], 'remaining_tokens': 0, 'used_tokens': 10})
    def test_valid_1(self):
        self.assertEqual(run({'window': 10, 'reserved': 10, 'chunks': [{'id': 'a', 'tokens': 1}]}), {'included': [], 'skipped': ['a'], 'remaining_tokens': 0, 'used_tokens': 10})
    def test_valid_2(self):
        self.assertEqual(run({'window': 10, 'reserved': 1, 'chunks': []}), {'included': [], 'skipped': [], 'remaining_tokens': 9, 'used_tokens': 1})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'window': 10, 'reserved': 11, 'chunks': []})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'window': 10, 'reserved': 0, 'chunks': [{'id': 'a', 'tokens': 0}]})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'window': 10, 'reserved': 0, 'chunks': [{'id': 'a', 'tokens': 1}, {'id': 'a', 'tokens': 1}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
