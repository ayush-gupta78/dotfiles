# Sources

## Adopted

- Lakshaya Sharma (LangerSword), https://github.com/LangerSword/dotfiles, `740a939dadb960f9126ce1da60823f3d86ce3975`, MIT notice retained for prior Kitty/alias work. `fastfetch/config.jsonc` was inspected at that revision; no part of its layout or unverified artwork is deployed. The `ff` shortcut calls the Ryoku wrapper. See `assets/README.md` for CC0 substitutes.
- LangerSword `kitty/kitty.conf`: inspected completely. The existing Ryoku base already matches its effective 11-point JetBrainsMono Nerd Font, beam/trail, close policy, Ctrl+C, Page Up/Down, and zoom. The prior 14-point margin is an adaptation of `21.75`. The native login shell is Fish already, so no `shell` override. No end4-generated palette include, no `search.py`/`scroll_mark.py`, no kitty-specific remote control, no replacement of Ctrl+F or the existing Ctrl+Shift+F move-pane binding. `Ctrl+Shift+H` retains native scrollback search via its pager.
- caioax, https://github.com/caioax/lyne-dots, `7190dbc7045d6b14da4e8fbfe1a2f697967e8dfb`, `tmux/.tmux.conf`, GPLv3 license text. Reference for same-directory splits only; no code copied. Approved Kitty actions use the installed native `launch`, `goto_layout`, and `--cwd=current` options, not tmux or TPM.
- yugaaank, https://github.com/yugaaank/dotfiles, `d28208fdd520ca64fd357842b99bee598500263d`, `zsh/.config/zsh/user.zsh`: reference for a short Git status command only. No repo-wide license found, so no file or code copied. `gss`, `gds`, and `lg` are the previously approved native Fish abbreviations, not a Zsh import.
- Ryoku maintainers, https://github.com/Ryoku-dev/ryoku, installed revision `0bf11741b22f69f22ad2733025671c7d0a5e1a47`, GPLv3 license text: `ryoku/shell/ipc/bar.go` is the native dock reference. No Ryoku source copied into this repository.
- Hyprland maintainers, https://github.com/hyprwm/Hyprland, tag `v0.57.2`: `src/config/lua/bindings/LuaBindingsConfigRules.cpp` and `src/managers/input/InputManager.cpp` document the Lua configuration and separate mouse/touchpad libinput paths. The touchpad setting is a local override, not copied source code.

## Inspected but excluded

- T1n777/Ryoku-config `dcf197526a91c26cf831f8b271da12118e0760b3`: Matugen/KDE hooks and editor suite not adopted. Ryoku already owns palette integration, and live Neovim changes were not approved.
- ilhamfirmansyahhub/geek-rice `56a2b2c73922cd3c53b3d125065011a1a805377f`: Brain components and full rice not adopted.
- thomasmartinoa/Orrery-dotfiles `2e45e2fd03348b2e76a88762632e15d8b8f11d75`: `kittyterminal/.config/kitty/kitty.conf` combines generated Orrery themes with other unwanted changes. Not adopted.
- frankroeder/dotfiles `57a38f8fe6e3413d55c5a27d5081c1b276017866`: Aurora/macOS-first developer reference only. Not adopted.
- Trygve Aaberge's https://github.com/trygveaa/kitty-kitten-search (`992c1f3d220dc3e1ae18a24b15fcaf47f4e61ff8` HEAD queried); LangerSword's derivative file identifies GPLv3. No scripts imported or launched.

All seven requested repository HEADs were checked and matched the inspected revisions. This establishes what was examined, not a guarantee of future maintenance.

## Neovim repair and developer tools

- folke/lazy.nvim: https://github.com/folke/lazy.nvim, `306a05526ada86a7b30af95c5cc81ffba93fef97` (MIT), checked out on its `main` branch at the recorded commit. No manager code vendored. The existing Ryoku seeded bootstrap file was not changed. The installed LazyVim is `855de2264b7522ee0946c75127acc2ddca674e1b` / `v16.0.3` from https://github.com/LazyVim/LazyVim (Apache-2.0); `lua/lazyvim/plugins/extras/lang/{python,clangd,rust}.lua` are imported by reference. The lockfile and `docs/neovim-sources.json` identify the exact plugins and parser revisions.
- User-local tools: Microsoft's Pyright 1.1.414 (`pyright` npm package; https://github.com/microsoft/pyright), Ruff 0.17.7, standalone Rust Analyzer (2026-12-07), and Tree-sitter CLI 0.27.2. Release URLs and archive digests are in `docs/neovim-sources.json`. The npm package lock is also recorded; tools and parser binaries are not tracked. The existing clangd, clang-format, GDB, Cargo, rustfmt and Clippy were reused; CMake 4.5.1 and pytest 9.2.0 ran in disposable uv environments.

## Fastfetch rotation and artwork

The offline selector is local glue, not copied from any dotfiles repository. It uses Linux advisory file locking and the existing Ryoku wrapper’s Fastfetch logo flags; Kitty’s [graphics protocol](https://sw.kovidgoyal.net/kitty/graphics-protocol/) handles rendering. See `assets/README.md` and the manifest for each artist, original media URL, license, credits, and hash. Files were kept byte-for-byte; no franchise asset was adopted.

The active private assets were supplied in the user’s Downloads folder. Original artist and redistribution rights were not verified; no imported media or identifying inventory was committed. The live manifest records hashes and that provenance status.
