"""Lock-protected, offline selector for the Ryoku Fastfetch logo only."""
import fcntl
import hashlib
import json
import os
import random
import re
import sys
import tempfile
from pathlib import Path

PATTERN = re.compile(r'[a-z0-9][a-z0-9-]*')
SCHEDULE = ('cool', 'funny', 'cool', 'funny', 'cool')
MODES = {'random', 'sequential', 'fixed', 'auto'}
GROUPS = {'all', 'cool', 'funny', 'existing'}
LIMIT = 3_000_000


def load_state(path, root):
    initial = dict(mode='random', category='all', last='', fixed='', turn=0, bags={})
    try:
        prior = json.loads(path.read_text())
        if (prior['mode'] in MODES - {'auto'} and prior['category'] in GROUPS
                and isinstance(prior['turn'], int) and prior['turn'] >= 0
                and isinstance(prior['last'], str) and isinstance(prior['fixed'], str)
                and isinstance(prior['bags'], dict)):
            return {k: prior[k] for k in initial}
    except (OSError, ValueError, KeyError, TypeError):
        if not path.exists():
            try:
                favorite = (root.parent/'active-gif').read_text().strip()
                if PATTERN.fullmatch(favorite):
                    initial.update(mode='fixed', fixed=favorite)
            except (OSError, UnicodeError):
                pass
    return initial


def persist(path, state):
    with tempfile.NamedTemporaryFile(mode='w', prefix='rotation-', dir=path.parent, delete=False) as out:
        json.dump(state, out, separators=(',', ':'))
        tmp = Path(out.name)
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


class Library:
    def __init__(self, root):
        self.root = root.resolve()
        self.entries = json.loads((root/'gif-library.json').read_text())
        self.personal = bool(self.entries) and all(x.get('local_only') is True for x in self.entries.values())

    def path(self, name):
        if name not in self.entries or not PATTERN.fullmatch(name):
            return None
        path = self.root/self.entries[name]['path']
        # Only manifest names and their exact, real files are eligible.
        try:
            if path.suffix.lower() == '.gif' and (self.personal or path.name == name+'.gif') and path.resolve() == path and path.is_relative_to(self.root):
                if path.is_file() and (0 < path.stat().st_size == self.entries[name].get('bytes') if self.personal else 0 < path.stat().st_size <= LIMIT):
                    return path
        except OSError:
            pass
        return None

    def verified(self, name):
        path = self.path(name)
        try:
            if path and hashlib.sha256(path.read_bytes()).hexdigest() == self.entries[name]['sha256']:
                return path
        except OSError:
            pass
        return None

    def names(self, category):
        return sorted(n for n, x in self.entries.items() if self.path(n) and
                      (category == 'all' or x['group'] == category or
                       (category == 'existing' and '/' not in x['path'])))


def select(library, state):
    favorite = state['fixed']
    if state['mode'] == 'fixed' and (path := library.verified(favorite)):
        state['last'] = favorite
        return path
    names = library.names(state['category'])
    last = state['last']
    if state['mode'] == 'sequential':
        order = [n for n in names if n > last] + [n for n in names if n <= last]
        for n in order:
            if path := library.verified(n):
                state.update(last=n, turn=state['turn']+1)
                return path
        return None

    first = SCHEDULE[state['turn'] % len(SCHEDULE)]
    deferred = None
    for group in (first, 'funny' if first == 'cool' else 'cool'):
        pool = {n for n in names if library.entries[n]['group'] == group}
        old = state['bags'].get(group, [])
        queue = list(dict.fromkeys(n for n in old if isinstance(n, str) and n in pool)) if isinstance(old, list) else []
        for _ in range(2):
            if not queue:
                queue = list(pool)
                random.shuffle(queue)
            state['bags'][group] = queue
            for n in queue[:]:
                path = library.verified(n)
                if not path:
                    queue.remove(n)
                    pool.discard(n)
                elif n != last:
                    queue.remove(n)
                    state.update(last=n, turn=state['turn']+1)
                    return path
                else:
                    deferred = (queue, n, path)
            if queue or not pool:
                break
    if deferred:
        queue, n, path = deferred
        # An alternate still in a just-completed group's next bag beats repeating.
        choices = [n for n in names if n != last]
        random.shuffle(choices)
        for alt in choices:
            if pick := library.verified(alt):
                group = library.entries[alt]['group']
                bag = [other for other in choices if other != alt and library.entries[other]['group'] == group]
                if last in names and library.entries[last]['group'] == group:
                    bag.append(last)
                state['bags'][group] = bag
                state.update(last=alt, turn=state['turn']+1)
                return pick
        queue.remove(n)
        state.update(last=n, turn=state['turn']+1)
        return path
    return None


def main(root, command, *args):
    library = Library(Path(root))
    if len(args) > 1 or command not in ('next', 'list', 'set', 'mode', 'category') or (command == 'next' and args):
        raise ValueError('Use ff-list [all|cool|funny|existing], ff-set NAME, ff-mode [random|sequential|fixed|auto], or ff-category [all|cool|funny|existing].')
    value = args[0] if args else None
    if command == 'list':
        category = value or 'all'
        if library.personal and category != 'all':
            raise ValueError('The personal GIF library is unfiltered; use ff-list.')
        if category not in GROUPS:
            raise ValueError('Unknown category; use all, cool, funny or existing.')
        for name in library.names(category):
            if library.verified(name):
                print(name)
        return 0

    os.umask(0o077)
    directory = Path(os.environ.get('XDG_STATE_HOME') or Path.home()/'.local/state')/'ryoku-fastfetch'
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory/'rotation.json'
    # Keep the lock on a separate inode; the JSON is atomically replaced.
    with (directory/'rotation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = load_state(path, library.root)
        if library.personal:
            state['category'] = 'all'
            if state['mode'] == 'fixed' and not library.verified(state['fixed']):
                state.update(mode='random', fixed='', bags={})
        if command == 'next':
            if not (pick := select(library, state)):
                return 1
            persist(path, state)
            print(pick)
            return 0
        if not value and command != 'set':
            print(state[command]); return 0
        if command == 'set':
            if not value or not library.verified(value):
                raise ValueError('Unknown or invalid GIF; see ff-list.')
            state.update(mode='fixed', fixed=value)
        elif command == 'mode':
            if value not in MODES:
                raise ValueError('Unknown mode; use random, sequential, fixed or auto.')
            mode = 'random' if value == 'auto' else value
            if mode == 'fixed' and not library.verified(state['fixed']):
                state['fixed'] = state['last'] if library.verified(state['last']) else ''
                if not state['fixed']:
                    state['fixed'] = next((n for n in library.names(state['category']) if library.verified(n)), '')
                if not state['fixed']:
                    raise ValueError('No valid GIF available to pin.')
            if mode != state['mode']:
                state.update(mode=mode, bags={})
        elif command == 'category':
            if library.personal and value != 'all':
                raise ValueError('The personal GIF library is unfiltered; use ff-category all.')
            if value not in GROUPS or not any(library.verified(n) for n in library.names(value)):
                raise ValueError('Unknown or empty category; use all, cool, funny or existing.')
            if value != state['category']:
                state.update(category=value, bags={})
        persist(path, state)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(*sys.argv[1:]))
    except (OSError, TypeError, ValueError, KeyError) as exc:
        sys.exit(f'Fastfetch GIF: {exc}')
