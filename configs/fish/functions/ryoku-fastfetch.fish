# Use the Ryoku wrapper for its native information profile and wallpaper palette.
function ryoku-fastfetch
    if status is-interactive; and set -q KITTY_WINDOW_ID; and test "$TERM" = xterm-kitty; and isatty stdout
        set -l base "$__fish_config_dir/../fastfetch"
        set -l logo (command /usr/bin/python3 "$base/rotate.py" "$base/gifs" next 2>/dev/null)
        if test -n "$logo"
            command ryoku-fastfetch --logo "$logo" --logo-type kitty-icat $argv
            return $status
        end
    end
    if isatty stdout
        command ryoku-fastfetch --logo CachyOS_small --logo-type small $argv
    else
        command ryoku-fastfetch $argv
    end
end
