# Keep the shipped Ryoku wrapper as the fallback outside interactive Kitty.
function ryoku-fastfetch
    if status is-interactive; and set -q KITTY_WINDOW_ID; and isatty stdout
        command fastfetch --config "$__fish_config_dir/../fastfetch/langersword.jsonc" $argv; and return
    end
    command ryoku-fastfetch $argv
end
