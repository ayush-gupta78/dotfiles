# Personal Fastfetch library

The 29 animated, unique GIFs supplied in Downloads were verified by full decoding and distinct image-region captures in Kitty using the normal Ryoku Fastfetch renderer. Source filenames and bytes were preserved. Private art never enters Git. The exact local inventory is `~/.config/fastfetch/gifs/gif-library.json`; its IDs are safe to enter at the `ff-set` prompt regardless of the original filename. The migration report includes original paths, sizes, SHA-256, and sample counts.

The selector recognizes an all-private manifest, ignores the old category restrictions, and draws from one shuffled bag. It retains sequential/fixed modes, concurrency locking and stale-file checks. `ff-mode auto` resumes random rotation. The shipped renderer, profile, Matugen palette, Kitty config and Fish startup are unchanged.

The backup is `/home/chaos/.local/state/ryoku-dotfiles/backups/20261213T164528Z-import-8tggdz57`; its `old-gifs/` holds the previous 23 images and their manifest. For the exact inverse command see `rollback.md`. Gallery assets in this repository are historical examples only.
