# Personal CachyOS + Ryoku dotfiles

Selective terminal customizations for the working Ryoku desktop. Do not copy the whole repository into `~/.config`, run an upstream installer, replace Quickshell, or install new packages to apply this collection. There is no remote or one-command installer.

Tested against CachyOS rolling, Ryoku 1:1.1.0.r6233.g0bf1174-1, Hyprland 0.57.2, Quickshell 0.3.2, Kitty 0.51.1, Fish 4.9.3, Fastfetch 2.72.0, and Matugen 4.2.0. Git and Lazygit are used by optional Fish abbreviations. Neovim 0.13 was tested with the pinned LazyVim lockfile and the original Ryoku seed. See `docs/development.md` for the user-local tools and test workflows.

Start with `MANIFEST.md` and `docs/rollback.md`. Check `ryoku owner` for each path on the target build. Back up and merge one component at a time. Keep the existing main Kitty and Fish configs, Matugen palettes, compositor modules, and Ryoku tool stores. Validate each merge before continuing. Reopening a terminal is enough for the Kitty/Fish changes.

`SOURCES.md` distinguishes borrowed configuration from native settings and local glue. `docs/workflows.md` explains the keys. `docs/compatibility.md` records exceptions and validation limits.
