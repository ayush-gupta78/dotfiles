# Selective rollback

This machine's private backup: `/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T104937Z-hghmjc0j`. Its `manifest.json` lists the before/after SHA-256 and modes. Check the current hash first. Stop and merge manually if a path has drifted; never overwrite newer user edits. The commands below assume Bash.

```sh
B=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T104937Z-hghmjc0j
check() { jq -r --arg p "$1" '.entries[$p] | "\(.expected_sha256)  \(.path)"' "$B/manifest.json" | sha256sum -c -; }
```

- All Kitty additions in this change, preserving prior margin: `check kitty/user.conf && cp -a -- "$B/home/chaos/.config/kitty/user.conf" "$HOME/.config/kitty/user.conf"`. To undo just D2 or T2, remove the corresponding `background_opacity 0.94` or `scrollback_lines 10000` line after checking. For only T1 remove the four `kitty_mod+alt` mappings listed in the repo config. Do not touch the base Kitty config. Open a new terminal.
- Only F1: remove the three `abbr --add` lines from `~/.config/fish/user.fish` after checking its hash. Do not change `ff`.
- Fastfetch is now handled by the dedicated section below; do not use the legacy initial-deployment manifest to overwrite the newer Fish files.
- Dock: `ryoku-shell dock show && ryoku-shell dock list --json`. Defaults materialized by the daemon may remain explicit; do not reset the full store.
- Undo touchpad reversal without bringing back the unwanted HyperX rule:

```sh
T=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T111925Z-touchpad-h2qe5bwg
jq -r '"\(.after_sha256)  \(.target)"' "$T/manifest.json" | sha256sum -c - &&
  cp -a -- "$B/home/chaos/.config/hypr/user.lua" "$HOME/.config/hypr/user.lua" &&
  ryoku wm act config.reload && hyprctl configerrors
```

The immediate pre-correction copy in `$T` contains the old HyperX rule; use the original `$B` copy above to turn off the touchpad change and keep the mouse restored. The hash guard refuses to overwrite later edits.
- Repository only: after verifying there are no new files/commits you want to keep, `mv -n -- "$HOME/my-ryoku-dotfiles" "$B/rollback/my-ryoku-dotfiles"`. This does not affect the deployed files. Neovim had no live change to roll back.

## Exact one-component commands

Run `check` before the first edit to a shared file. After a selective rollback, its whole-file hash will intentionally differ from the manifest. Before a second selective edit to that same file, review `diff -u` against the repository's version and confirm the only differences are the earlier intentional reversals.

```sh
# D2 only: restore the inherited Kitty opacity.
check kitty/user.conf && sed -i '/^background_opacity 0\.94$/d' "$HOME/.config/kitty/user.conf"
# T2 only: restore inherited scrollback.
check kitty/user.conf && sed -i '/^scrollback_lines 10000$/d' "$HOME/.config/kitty/user.conf"
# T1 only: remove the four exact bindings added by this project.
check kitty/user.conf && sed -i \
  -e '/^map kitty_mod+alt+l goto_layout splits$/d' \
  -e '/^map kitty_mod+alt+v launch --location=vsplit --cwd=current$/d' \
  -e '/^map kitty_mod+alt+s launch --location=hsplit --cwd=current$/d' \
  -e '/^map kitty_mod+alt+n launch --type=tab --cwd=current$/d' \
  "$HOME/.config/kitty/user.conf"
# F1 only: keep the Fastfetch alias and startup selector.
check fish/user.fish && sed -i \
  -e '/^[[:space:]]*abbr --add gss -- git status --short --branch$/d' \
  -e '/^[[:space:]]*abbr --add gds -- git diff --staged$/d' \
  -e '/^[[:space:]]*abbr --add lg -- lazygit$/d' \
  "$HOME/.config/fish/user.fish"
```

## GIF integration and Neovim repair (latest rollout)

Fastfetch backup: `/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T113713Z-fetch-71i5kfy5`. Original Ryoku profile/PNG were not modified; the manifest also protects the pre-update Fish files and old profile. To disable the GIF while keeping the original Ryoku banner and `ff`, move only the autoload selector out of Fish's function search path. The `ff` alias then calls the system wrapper directly:

```sh
F=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T113713Z-fetch-71i5kfy5
fn=fish/functions/ryoku-fastfetch.fish
jq -r --arg p "$fn" '.entries[$p] | "\(.after_sha256)  \(.path)"' "$F/manifest.json" | sha256sum -c - &&
  mv -n -- "$HOME/.config/$fn" "$F/gif-selector.disabled.fish"
```

Open a new Kitty session. To revert completely to the previous static LangerSword layout, after checking the affected hashes, restore `home/chaos/.config/fish/user.fish`, `home/chaos/.config/fish/functions/ryoku-fastfetch.fish`, and `home/chaos/.config/fastfetch/langersword.jsonc` from `$F` to their matching home paths with `cp -a`. Move the two new autoload functions and the project-created GIF directory to a new private backup location if you no longer want them. Never replace the original `fastfetch/config.jsonc`.

Neovim backup: `/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T114811Z-nvim-uze8sag6`. Close Neovim before rollback. The following moves aside only the directories/config files introduced or replaced by the repair, then restores the original incomplete checkout. Review any changes since deployment first; plugin data can contain intentionally updated revisions. The rest of your Neovim config, state, and any new projects remain in place.

```sh
N=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T114811Z-nvim-uze8sag6
D="$HOME/.local/share/nvim"
C="$HOME/.config/nvim"
jq -r '.new_config_sha256 | to_entries[] | "\(.value)  \(.key)"' "$N/manifest.json" | sha256sum -c - || exit 1
mkdir -m 700 -- "$N/rollback-current" || exit 1
mv -n -- "$D/lazy" "$D/site" "$D/ryoku-tools" "$C/lazy-lock.json" "$C/lua/plugins/90-dev-extras.lua" "$N/rollback-current/" &&
  mv -n -- "$N/lazy-before" "$D/lazy"
```

For Fastfetch or editor changes, see the per-file private manifests before touching data. Rollback will not delete any asset, user configuration, or plugin checkout.


## Roll back automatic rotation only

Stop opening new Kitty windows while rolling back, and use an existing shell. This restores the previous selector and preserves the original ten GIFs. The manifest check aborts if any deployed file has changed. New assets/functions are moved aside, not deleted; the optional runtime preferences can remain, unused by the old selector.

```sh
ROTATION_BACKUP=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T121322Z-rotation-7aak64eb
export ROTATION_BACKUP
/usr/bin/python3 - <<'PY'
import hashlib, json, os, pathlib, subprocess
b=pathlib.Path(os.environ['ROTATION_BACKUP']); m=json.loads((b/'manifest.json').read_text())
digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
for e in m['entries'].values():
    p=pathlib.Path(e['path'])
    if p.is_symlink() or not p.is_file() or digest(p)!=e['new_sha256']:
        raise SystemExit('Changed since deployment: '+str(p))
    if e['existed'] and digest(pathlib.Path(e['backup']))!=e['prior_sha256']:
        raise SystemExit('Backup integrity mismatch: '+str(p))
rollback=b/'rollback-current'; rollback.mkdir(mode=0o700)
for key,e in m['entries'].items():
    p=pathlib.Path(e['path']); dest=rollback/key; dest.parent.mkdir(parents=True,exist_ok=True)
    p.rename(dest)
    if e['existed']:
        subprocess.run(['cp','-a','--',e['backup'],str(p)],check=True)
for name in reversed(m['created_dirs']):
    p=pathlib.Path(name)
    if p.is_dir() and not any(p.iterdir()): p.rmdir()
PY
```

After that, open a new Kitty. To undo only a favorite selection, use `ff-mode auto` instead of rolling back files.

## Personal GIF import

Use the following in an existing shell; close other new Kitty sessions first. Add `--check` to preview without moving files. The script verifies the backup and refuses occupied Downloads destinations or edited active contents. It returns the imported files to their original paths and restores the old collection and state. Open a new Kitty session after rollback.

    /usr/bin/python3 ~/my-ryoku-dotfiles/scripts/rollback-fastfetch-import.py ~/.local/state/ryoku-dotfiles/backups/20261213T164528Z-import-8tggdz57

Reverting the repository commit alone does not restore live files.
