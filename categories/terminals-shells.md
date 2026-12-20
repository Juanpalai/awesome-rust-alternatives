# Terminals and Shells

Terminal emulators, shells, prompts and multiplexers for a faster command line.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Alacritty | Windows Terminal / iTerm2 | A fast GPU-accelerated terminal emulator with no tabs or splits, configured through a simple text file. | Windows · macOS · Linux | Terminal | Apache-2.0 | 2026-12 | Beta | [Website](https://alacritty.org) | [GitHub](https://github.com/alacritty/alacritty) |
| Atuin | bash history / Ctrl+R | A searchable, encrypted shell history that syncs across machines. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Website](https://atuin.sh/) | [GitHub](https://github.com/atuinsh/atuin) |
| fish | bash / zsh | A user-friendly shell with autosuggestions, syntax highlighting and simple scripting, rewritten in Rust. | Linux · macOS | Terminal | GPL-2.0-only | 2026-12 | Stable | [Website](https://fishshell.com/) | [GitHub](https://github.com/fish-shell/fish-shell) |
| Nushell | bash / zsh | A shell that treats command output as structured tables you can filter, sort and export. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Beta | [Website](https://www.nushell.sh/) | [GitHub](https://github.com/nushell/nushell) |
| Rio | Windows Terminal / iTerm2 | A GPU-accelerated terminal emulator with tabs, splits and a web-rendered interface for desktops and browsers. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Beta | [Website](https://rioterm.com/) | [GitHub](https://github.com/raphamorim/rio) |
| Starship | Oh My Zsh / Powerlevel10k | A fast, customizable shell prompt that shows Git, language and runtime information in any shell. | Windows · macOS · Linux | Terminal | ISC | 2026-11 | Stable | [Website](https://starship.rs/) | [GitHub](https://github.com/starship/starship) |
| Warp | Terminal on macOS / Windows Terminal | A modern terminal window with built-in AI assistance and smarter command editing. | Windows · macOS · Linux | GUI | AGPL-3.0-only | 2026-12 | Stable | [Download](https://www.warp.dev/download) | [GitHub](https://github.com/warpdotdev/warp) |
| WezTerm | Windows Terminal / iTerm2 / tmux | A GPU terminal emulator and multiplexer with tabs, panes and Lua configuration on all major platforms. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Beta | [Website](https://wezterm.org/) | [GitHub](https://github.com/wezterm/wezterm) |
| Zellij | tmux / Windows Terminal tabs | Splits the terminal into panes and tabs that keep running after you disconnect. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Beta | [Website](https://zellij.dev/) | [GitHub](https://github.com/zellij-org/zellij) |

### Why choose it

- **Alacritty** — GPU rendering with a small, reliable, text-based configuration.
- **Atuin** — Searchable, encrypted history synced across machines.
- **fish** — Friendly defaults and autosuggestions out of the box.
- **Nushell** — Structured tables instead of plain-text pipelines.
- **Rio** — GPU rendering with tabs, splits and browser embedding.
- **Starship** — One fast prompt that works across every shell.
- **Warp** — Built-in AI coding agent, or bring your own.
- **WezTerm** — Tabs, panes, multiplexing and Lua configuration in one terminal.
- **Zellij** — Beginner-friendly shortcuts and built-in layouts.

### Notes

- WezTerm has no tagged release since 2024-02; nightly builds are current, and its Cargo manifests omit an SPDX field while `LICENSE.md` is plainly MIT.
- Alacritty has no tabs or splits; pair it with a multiplexer for panes.
- fish has no native Windows build; Windows users run it under WSL. Its bundled components carry other licenses (LGPL-2.0-or-later, MIT and PSF-2.0) in addition to GPL-2.0-only.
- Nushell is pre-1.0 and occasionally changes command syntax.
- Atuin sync needs an Atuin account or a self-hosted server.
- Zellij is pre-1.0, and its configuration can change between releases.
- Warp is built around AI features. The UI framework crates are MIT-licensed (LICENSE-MIT); the rest is AGPL-3.0. The latest tagged stable release is from June 2026.

Data checked: December 2026.

[Back to the catalog](../README.md)
