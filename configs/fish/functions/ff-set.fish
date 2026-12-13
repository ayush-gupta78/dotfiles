function ff-set --description 'Choose a Fastfetch GIF for future banners'
    if test (count $argv) -ne 1; or not string match -qr '^[a-z0-9][a-z0-9-]*$' -- "$argv[1]"
        printf 'Usage: ff-set NAME (see ff-list)\n' >&2
        return 2
    end
    set -l base "$__fish_config_dir/../fastfetch"
    if not test -r "$base/gifs/$argv[1].gif"
        printf 'Unknown GIF: %s\n' "$argv[1]" >&2
        return 2
    end
    printf '%s\n' "$argv[1]" > "$base/active-gif"
end
