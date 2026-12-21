# Destination manifest

Repository file | Live target | Operation
---|---|---
`configs/kitty/user.conf` | `/home/chaos/.config/kitty/user.conf` | Merge only the approved margin, background opacity, scrollback, and bindings. Leave the shipped Ryoku Kitty base and palette files alone.
`configs/fish/user.fish` | `/home/chaos/.config/fish/user.fish` | Merge into the existing interactive block. Preserve Fish initialization.
`configs/fish/functions/ryoku-fastfetch.fish` | `/home/chaos/.config/fish/functions/ryoku-fastfetch.fish` | Keep Ryoku startup and its effective palette. Override only the logo through the vendor wrapper.
`configs/fish/functions/{ff-list,ff-set,ff-mode,ff-category}.fish` | `/home/chaos/.config/fish/functions/` | Install as independent Fish autoload functions.
`assets/fastfetch/**/*.gif` | `/home/chaos/.config/fastfetch/gifs/` | Preserve relative root, `cool/`, and `funny/` paths. Copy licensed GIFs unchanged alongside credits.
`assets/fastfetch/gif-library.json` | `/home/chaos/.config/fastfetch/gifs/gif-library.json` | Installed names, paths, author, rights and integrity hashes.
`configs/fastfetch/rotate.py` | `/home/chaos/.config/fastfetch/rotate.py` | Offline selector; standard Python library only.
Runtime mode and queue (not tracked) | `${XDG_STATE_HOME:-$HOME/.local/state}/ryoku-fastfetch/` | `rotation.json` and `rotation.lock` are local state.
`configs/nvim/lazy-lock.json` | `/home/chaos/.config/nvim/lazy-lock.json` | Deploy after verifying the exact manager and plugin revisions.
`configs/nvim/lua/plugins/90-dev-extras.lua` | `/home/chaos/.config/nvim/lua/plugins/90-dev-extras.lua` | Add three official language extras, use reviewed binaries under nvim data; leave the rest of the seed alone.
`configs/hypr/touchpad.lua` | `/home/chaos/.config/hypr/user.lua` | Merge the touchpad-only natural scrolling option. If migrating from the original revision, remove its HyperX-specific override. Leave the other input settings untouched.
`configs/ryoku/desktop-appearance.json` | Ryoku Settings > Desktop > Bar; Appearance > Window style > Borders | Ryoku 2: select Orpheus, apply the recorded bar layout and preferences, and set the recorded border colours. This is a settings recipe, not a replacement for `shell.json` or `desktop.json`.
Native dock setting (no store tracked) | `/home/chaos/.config/ryoku/shell.json` | QS Bar Settings > Dock off, or `ryoku-shell dock hide`. Do not edit or restore the entire store over other choices.

The original Ryoku Fastfetch profile and image, Ryoku Neovim seed, and compositor config remain in place. No package installs, unit changes, login/boot changes, or new global Git settings.

The licensed examples above are archived in Git, not active here. Do not deploy them over `~/.config/fastfetch/gifs/`. The current private library and manifest must stay outside Git. See `docs/fastfetch-personal.md`.
