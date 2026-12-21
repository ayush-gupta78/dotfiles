-- Official LazyVim extras; see SOURCES.md in the personal dotfiles repository.
local tools = vim.fn.stdpath("data") .. "/ryoku-tools/bin"
if vim.fn.isdirectory(tools) == 1 then
  vim.env.PATH = tools .. ":" .. vim.env.PATH
end

return {
  { import = "lazyvim.plugins.extras.lang.python" },
  { import = "lazyvim.plugins.extras.lang.clangd" },
  { import = "lazyvim.plugins.extras.lang.rust" },
  -- Use the reviewed user-local servers and installed clangd, not Mason duplicates.
  { "mason-org/mason.nvim", opts = function(_, opts) opts.ensure_installed = {} end },
  {
    "neovim/nvim-lspconfig",
    opts = { servers = { pyright = { mason = false }, ruff = { mason = false }, clangd = { mason = false } } },
  },
  {
    "stevearc/conform.nvim",
    opts = { formatters_by_ft = { python = { "ruff_format" }, c = { "clang_format" }, cpp = { "clang_format" }, rust = { "rustfmt" } } },
  },
}
