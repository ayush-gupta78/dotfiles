import collections, concurrent.futures, hashlib, json, os, pathlib, shutil, subprocess, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT/'configs/fastfetch/rotate.py'
REAL = ROOT/'assets/fastfetch/samurai-idle.gif'

class RotationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT)
        self.dir = pathlib.Path(self.tmp.name)
        self.lib = self.dir/'library'; self.lib.mkdir()
        self.state = self.dir/'state'
        self.env = dict(os.environ, XDG_STATE_HOME=str(self.state))
        entries = {}
        for name, group in (('blade','cool'),('dash','cool'),('shadow','cool'),('cat','funny'),('slime','funny')):
            p = self.lib/(name+'.gif'); shutil.copyfile(REAL,p)
            entries[name]={'group':group,'path':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        (self.lib/'gif-library.json').write_text(json.dumps(entries))
    def tearDown(self): self.tmp.cleanup()
    def cli(self,*args,okay=True):
        p = subprocess.run(['/usr/bin/python3',str(SOURCE),str(self.lib),*args],env=self.env,capture_output=True,text=True,timeout=10)
        if okay: self.assertEqual(p.returncode,0,p.stderr)
        return p.stdout.strip()
    def pick(self): return pathlib.Path(self.cli('next')).stem
    def test_default_ratio_coverage_and_no_repeat(self):
        names=[self.pick() for _ in range(20)]
        self.assertTrue(all(a!=b for a,b in zip(names,names[1:])),names)
        self.assertEqual(set(names[:5]),{'blade','dash','shadow','cat','slime'})
        self.assertEqual(sum(x in {'cat','slime'} for x in names),8)
    def test_sequential_fixed_and_resume(self):
        self.cli('mode','sequential')
        self.assertEqual([self.pick() for _ in range(6)],['blade','cat','dash','shadow','slime','blade'])
        self.cli('set','cat'); self.assertEqual([self.pick(),self.pick()],['cat','cat'])
        self.cli('mode','auto'); self.assertNotEqual(self.pick(),'cat')
    def test_category_excludes_other_groups_and_skips_corrupt_missing(self):
        self.cli('category','cool'); self.cli('mode','sequential'); (self.lib/'blade.gif').write_bytes(b'corrupt'); (self.lib/'dash.gif').unlink();
        self.assertEqual([self.pick(),self.pick()],['shadow','shadow'])
        self.assertEqual(self.cli('list','cool'),'shadow')
    def test_concurrent_access_commits_every_selection(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
            results=list(pool.map(lambda _:self.pick(),range(20)))
        self.assertEqual(collections.Counter(results),{a:4 for a in ('blade','cat','dash','shadow','slime')})
        st=json.loads((self.state/'ryoku-fastfetch/rotation.json').read_text()); self.assertEqual(st['turn'],20)
    def test_corrupt_state_resets_and_legacy_pin_is_respected(self):
        p=self.state/'ryoku-fastfetch';p.mkdir(parents=True); (p/'rotation.json').write_text('{')
        self.assertIn(self.pick(),{'blade','cat','dash','shadow','slime'})
        (p/'rotation.json').unlink();(self.lib.parent/'active-gif').write_text('dash\n')
        self.assertEqual([self.pick(),self.pick()],['dash','dash'])

if __name__=='__main__': unittest.main()
