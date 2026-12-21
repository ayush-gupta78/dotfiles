"""Restore a private Fastfetch migration from its report and backup directory."""
import fcntl
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

b = Path(sys.argv[1]).resolve(strict=True)
h = Path.home()
f = h/'.config/fastfetch'
state = Path(os.environ.get('XDG_STATE_HOME') or h/'.local/state')/'ryoku-fastfetch'
m = json.loads((b/'report.json').read_text())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def require(ok, why):
    if not ok:
        raise SystemExit(why)

with (state/'rotation.lock').open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    require(m['status'] == 'verified', 'Not a verified import backup')
    require(sha(f/'rotate.py') == m['installed_script_sha256'], 'Selector changed')
    require(sha(f/'gifs/gif-library.json') == m['manifest_sha256'], 'Manifest changed')
    require({x.name for x in (f/'gifs').iterdir()} == {x['name'] for x in m['imports']} | {'gif-library.json'}, 'Active library changed')
    require(all(sha(b/'old-gifs'/n) == digest for n,digest in m['old_inventory'].items()), 'Backup integrity changed')
    require(not (b/'personal-manifest.rolled-back.json').exists() and not (b/'rotation.after.json').exists(), 'Rollback outputs already exist')
    for x in m['imports']:
        source = Path(x['src']); p = f/'gifs'/x['name']
        require(source.is_relative_to(h/'Downloads') and source.parent.is_dir() and source.parent.resolve() == source.parent and not os.path.lexists(source), f'Unsafe or occupied Downloads destination: {source}')
        require(p.parent == f/'gifs' and not p.is_symlink() and sha(p) == x['sha'], f'Asset changed: {p}')
    if '--check' in sys.argv[2:]:
        print('Rollback preflight passed; no files moved.')
        sys.exit(0)
    for x in m['imports']:
        (f/'gifs'/x['name']).rename(x['src'])
    (f/'gifs/gif-library.json').rename(b/'personal-manifest.rolled-back.json')
    (f/'gifs').rmdir()
    (b/'old-gifs').rename(f/'gifs')
    shutil.copy2(b/'rotate.before.py',f/'rotate.py')
    if (state/'rotation.json').exists():
        (state/'rotation.json').rename(b/'rotation.after.json')
    if (b/'rotation.before.json').exists():
        shutil.copy2(b/'rotation.before.json',state/'rotation.json')
    print('Restored old Fastfetch collection and returned imported GIFs to Downloads.')
