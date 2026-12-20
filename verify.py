"""Run from a source checkout with the skill requirements installed."""
import re
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

ROOT = Path(__file__).resolve().parent
SK = ROOT / 'skills/wek486-mode'
sys.path.insert(0, str(SK / 'scripts'))
from check import KINDS, bundle, read, validate


class Contract(unittest.TestCase):
    def setUp(self):
        self.t, self.r, self.h = [read(SK / 'examples' / (k + '.json')) for k in KINDS]

    def test_bundle(self):
        bundle(self.t, self.r, self.h)
        for state in ('partial', 'failed', 'blocked'):
            validate('result', dict(self.r, status=state, verification=dict(status='not_run', checks=[])))

    def test_reject(self):
        for field, value in [('verification', dict(status='not_run', checks=[])),
                             ('evidence', []), ('unresolved_issues', ['pending']),
                             ('status', 'ok'), ('summary', 'token=sample')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate('result', dict(self.r, **{field:value}))
        for field in self.t:
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate('task', {k:v for k,v in self.t.items() if k != field})
        for path in ['../file', '/file', 'C:/file', './file', 'a\\b']:
            with self.assertRaises(ValueError):
                validate('task', dict(self.t, write_scope=[path]))

    def test_mismatch(self):
        for field in ['task_id', 'repository_revision', 'objective', 'verification']:
            with self.assertRaises(ValueError):
                bundle(self.t, self.r, dict(self.h, **{field:'wrong'}))
        with self.assertRaisesRegex(ValueError, 'outside scope'):
            bundle(self.t, dict(self.r, changed_files=['x']), dict(self.h, changed_files=['x']))

    def test_structure(self):
        entry = (SK / 'SKILL.md').read_text('utf8')
        self.assertTrue(entry.startswith('---\nname: wek486-mode\ndescription: '))
        flows = list((SK/'references/flows').glob('*.md'))
        self.assertEqual(len(flows), 16)
        for path in flows:
            self.assertIn(path.stem, entry)
        for path in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text('utf8')):
                if not link.startswith('https://'):
                    self.assertTrue((path.parent / link).is_file(), (path, link))
        for path in (SK/'references').glob('*.md'):
            self.assertIn(path.name, entry)
        self.assertEqual((ROOT/'LICENSE').read_bytes(), (SK/'LICENSE').read_bytes())

    def test_transfer(self):
        folder = ROOT / 'evals/transfer'
        bundle(*(read(folder/(k+'.json')) for k in KINDS))
        self.assertEqual((folder/'received.py').read_text(), (ROOT/'evals/C/cart.py').read_text())

    def test_replay(self):
        for group in ('A', 'C'):
            with TemporaryDirectory() as folder:
                target = Path(folder)
                for name in ('cart.py', 'test_cart.py'):
                    (target/name).write_bytes((ROOT/'evals'/group/name).read_bytes())
                fixed = (target/'cart.py').read_bytes()
                probe = "import cart; x=[7,7,7]; assert cart.total(x)==21 and x==[7,7,7] and cart.total([])==0"
                subprocess.run([sys.executable, '-B', '-c', probe], cwd=folder, check=True)
                (target/'cart.py').write_bytes((ROOT/'evals/base/cart.py').read_bytes())
                def run():
                    return subprocess.run([sys.executable,'-B','-m','unittest','-v'],
                                          cwd=folder, capture_output=True, text=True)
                before = run()
                self.assertEqual(before.returncode, 1)
                self.assertIn('15 != 25', before.stderr)
                (target/'cart.py').write_bytes(fixed)
                after = run()
                self.assertEqual(after.returncode, 0, after.stderr)
                self.assertIn('Ran 2 tests', after.stderr)
                print(group, '15 != 25 -> 2/2 passed')


if __name__ == '__main__':
    unittest.main(verbosity=2)
