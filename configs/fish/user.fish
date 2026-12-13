if status is-interactive
    alias ff 'fastfetch --config "$__fish_config_dir/../fastfetch/langersword.jsonc"'
    abbr --add gss -- git status --short --branch
    abbr --add gds -- git diff --staged
    abbr --add lg -- lazygit
end
