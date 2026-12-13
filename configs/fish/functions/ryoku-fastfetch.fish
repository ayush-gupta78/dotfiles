# Keep the vendor renderer and its wallpaper-generated profile; override only the logo.
function ryoku-fastfetch
    if status is-interactive; and set -q KITTY_WINDOW_ID; and test "$TERM" = xterm-kitty; and isatty stdout
        set -l base "$__fish_config_dir/../fastfetch"
        set -l choice samurai-segel
        if test -r "$base/active-gif"
            read -l saved < "$base/active-gif"
            if string match -qr '^[a-z0-9][a-z0-9-]*$' -- "$saved"
                set choice "$saved"
            end
        end
        if test -r "$base/gifs/$choice.gif"
            command ryoku-fastfetch --logo "$base/gifs/$choice.gif" --logo-type kitty-icat $argv
            return $status
        end
    end
    if isatty stdout
        # The vendor falls back to no artwork when Chafa is absent. Use ASCII here.
        command ryoku-fastfetch --logo CachyOS_small --logo-type small $argv
    else
        command ryoku-fastfetch $argv
    end
end
