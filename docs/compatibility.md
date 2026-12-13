# Compatibility and verification

Kitty loaded margin 14, opacity 0.94 and 10,000 scrollback lines without parser errors. Font, palette, shell choice, cursor and existing shortcuts remained inherited. Injected the four real chords only into a private smoke window; the private Kitty socket confirmed Splits, two panes, a second tab and matching cwd. The live config does not enable remote control. The 10,000 setting was parsed, not filled with a 10,000-line empirical workload.

A real Kitty PTY showed the adopted Fastfetch appearance at startup. A non-Kitty Fish session retained the Ryoku banner. The fresh interactive Fish test resolved the abbreviations and ran `ff`; the profile reported 1491 packages correctly. Kitty graphics detection passed; an isolated test with LangerSword's `1.gif` generated six distinct captures of the logo region. No GIF is deployed. Bright-wallpaper readability was not measured.

The dock flag is false and the `ryoku-dock` layer is absent. Already mapped Kitty and Firefox clients stayed mapped during the operation. The daemon normalized three missing fields to their defaults: edgeGap=0, revealOnEmpty=true, windowPreviews=true. The shell was not restarted. Launcher layer appeared and disappeared in an open/close smoke test. Hyprland reported no config errors; Ryoku Shell, Ryogami and idle services were active; wallpaper-following theme and palette inputs were unchanged. No reboot or wallpaper switch was performed.

External HyperX Pulsefire Core: the USB event-mouse link and exact Hyprland device name were identified. A minimal Lua config passed the installed parser and the live config reloaded without errors. Global mouse/touchpad natural-scroll, scroll factor, and sensitivity were unchanged. A human wheel movement in Firefox and Kitty was not observed; synthetic scroll events are not a test of a physical-device override.

Neovim clean isolated execution passed with Wayland clipboard tools found. The live lazy.nvim directory lacks `lua/lazy/init.lua`; no LazyVim lockfile was found. No live startup, plugin fetch or repair was performed.
