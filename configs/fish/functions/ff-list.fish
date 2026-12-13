function ff-list --description 'List verified Fastfetch GIF names'
    for gif in "$__fish_config_dir/../fastfetch/gifs/"*.gif
        string replace -r '\.gif$' '' -- (path basename "$gif")
    end
end
