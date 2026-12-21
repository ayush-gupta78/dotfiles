function ff-category
    set -l base "$__fish_config_dir/../fastfetch"
    command /usr/bin/python3 "$base/rotate.py" "$base/gifs" category $argv
end
