# Selective rollback

This machine's private backup: `/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T104937Z-hghmjc0j`. Its `manifest.json` lists the before/after SHA-256 and modes. Check the current hash first. Stop and merge manually if a path has drifted; never overwrite newer user edits. The commands below assume Bash.

```sh
B=/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T104937Z-hghmjc0j
check() { jq -r --arg p "$1" '.entries[$p] | "\(.expected_sha256)  \(.path)"' "$B/manifest.json" | sha256sum -c -; }
```

- All Kitty additions in this change, preserving prior margin: `check kitty/user.conf && cp -a -- "$B/home/chaos/.config/kitty/user.conf" "$HOME/.config/kitty/user.conf"`. To undo just D2 or T2, remove the corresponding `background_opacity 0.94` or `scrollback_lines 10000` line after checking. For only T1 remove the four `kitty_mod+alt` mappings listed in the repo config. Do not touch the base Kitty config. Open a new terminal.
- Only F1: remove the three `abbr --add` lines from `~/.config/fish/user.fish` after checking its hash. Do not change `ff`.
- Only Fastfetch integration: after checks, set the alias line back to `alias ff 'fastfetch'`, retaining the three abbreviations. Move the project-created files out with `check fish/functions/ryoku-fastfetch.fish && mv -n -- "$HOME/.config/fish/functions/ryoku-fastfetch.fish" "$B/rollback/ryoku-fastfetch.fish"` and `check fastfetch/langersword.jsonc && mv -n -- "$HOME/.config/fastfetch/langersword.jsonc" "$B/rollback/langersword.jsonc"`. If the project-created `fish/functions` directory is empty, `rmdir -- "$HOME/.config/fish/functions"` removes only that empty directory. For undoing both F1 and the alias in one step: `check fish/user.fish && cp -a -- "$B/home/chaos/.config/fish/user.fish" "$HOME/.config/fish/user.fish"`. Open a new Fish session.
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
# Fastfetch only: keep the Git abbreviations. Run the two guarded moves above afterward.
check fish/user.fish && sed -i "/^[[:space:]]*alias ff .*langersword\.jsonc.*$/c\    alias ff 'fastfetch'" "$HOME/.config/fish/user.fish"
```
