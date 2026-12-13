# Destination manifest

Repository file | Live target | Operation
---|---|---
`configs/kitty/user.conf` | `/home/chaos/.config/kitty/user.conf` | Merge only the approved margin, background opacity, scrollback, and bindings. Leave the shipped Ryoku Kitty base and palette files alone.
`configs/fish/user.fish` | `/home/chaos/.config/fish/user.fish` | Merge into the existing interactive block. Preserve Fish initialization.
`configs/fish/functions/ryoku-fastfetch.fish` | `/home/chaos/.config/fish/functions/ryoku-fastfetch.fish` | Add the optional interactive Kitty startup selector. Keep the original system wrapper as fallback.
`configs/fastfetch/langersword.jsonc` | `/home/chaos/.config/fastfetch/langersword.jsonc` | Add an independent profile; never overwrite the original `config.jsonc`.
`configs/hypr/touchpad.lua` | `/home/chaos/.config/hypr/user.lua` | Merge the touchpad-only natural scrolling option. If migrating from the original revision, remove its HyperX-specific override. Leave the other input settings untouched.
Native dock setting (no store tracked) | `/home/chaos/.config/ryoku/shell.json` | QS Bar Settings > Dock off, or `ryoku-shell dock hide`. Do not edit or restore the entire store over other choices.

`assets/` contains documentation, not unlicensed artwork. No live LazyVim destinations. No package installs, unit changes, login/boot changes, or new global Git settings.
