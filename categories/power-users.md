# Power Users

CLI text, data, Git, network and keyboard utilities that replace familiar commands with faster, friendlier ones.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| bandwhich | nettop / Resource Monitor | Shows which processes use network bandwidth in a live terminal table. | Windows · macOS · Linux | Terminal | MIT | 2026-05 | Beta | [Download](https://github.com/imsnif/bandwhich/releases) | [GitHub](https://github.com/imsnif/bandwhich) |
| bat | cat | Shows file contents with syntax highlighting, line numbers and Git change markers. | Windows · macOS · Linux | Terminal | MIT OR Apache-2.0 | 2026-12 | Stable | [Download](https://github.com/sharkdp/bat/releases) | [GitHub](https://github.com/sharkdp/bat) |
| bottom | top / Task Manager | Shows live CPU, memory, disk and network graphs in a terminal dashboard. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Website](https://bottom.pages.dev/) | [GitHub](https://github.com/ClementTsang/bottom) |
| delta | diff | Shows code changes side by side with colors, line numbers and clear highlighting. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Website](https://dandavison.github.io/delta/) | [GitHub](https://github.com/dandavison/delta) |
| dust | du | Shows which folders use the most disk space as an easy-to-read tree. | Windows · macOS · Linux | Terminal | Apache-2.0 | 2026-11 | Stable | [Download](https://github.com/bootandy/dust/releases) | [GitHub](https://github.com/bootandy/dust) |
| eza | ls | Lists files with colors, icons, Git status and readable sizes. | Windows · macOS · Linux | Terminal | EUPL-1.2 | 2026-07 | Stable | [Website](https://eza.rocks/) | [GitHub](https://github.com/eza-community/eza) |
| fd | find | Finds files and folders by name using simple patterns and sensible defaults. | Windows · macOS · Linux | Terminal | MIT OR Apache-2.0 | 2026-12 | Stable | [Download](https://github.com/sharkdp/fd/releases) | [GitHub](https://github.com/sharkdp/fd) |
| Gelato | Scoop | Installs, updates and removes Windows apps using the same commands and app collections as Scoop. | Windows | Terminal | MIT | 2026-12 | Beta | [Download](https://github.com/usegelato/gelato/releases) | [GitHub](https://github.com/usegelato/gelato) |
| GitUI | GitHub Desktop / Sourcetree | A keyboard-driven terminal client for browsing Git history, staging changes and committing. | Windows · macOS · Linux | Terminal | MIT | 2026-10 | Beta | [Download](https://github.com/gitui-org/gitui/releases) | [GitHub](https://github.com/gitui-org/gitui) |
| gping | ping | Ping hosts and draw live latency graphs in the terminal. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Download](https://github.com/orf/gping/releases) | [GitHub](https://github.com/orf/gping) |
| Kanata | Karabiner-Elements / AutoHotkey | Remaps keys and builds layered keyboard layouts with home-row mods, macros, tap-hold and mouse actions. | Windows · macOS · Linux | Terminal | LGPL-3.0-only | 2026-11 | Stable | [Download](https://github.com/jtroo/kanata/releases/latest) | [GitHub](https://github.com/jtroo/kanata) |
| procs | ps / Task Manager | Lists running processes with readable columns, colors and a tree view. | Windows · macOS · Linux | Terminal | MIT | 2026-11 | Stable | [Download](https://github.com/dalance/procs/releases) | [GitHub](https://github.com/dalance/procs) |
| ripgrep | grep | Searches inside files and folders very fast while skipping ignored and binary files. | Windows · macOS · Linux | Terminal | Unlicense OR MIT | 2026-11 | Stable | [Download](https://github.com/BurntSushi/ripgrep/releases) | [GitHub](https://github.com/BurntSushi/ripgrep) |
| RustScan | Nmap | A fast port scanner that finds open ports quickly and then hands them to Nmap for deeper inspection. | Windows · macOS · Linux | Terminal | GPL-3.0-only | 2026-11 | Stable | [Download](https://github.com/bee-san/RustScan/releases) | [GitHub](https://github.com/bee-san/RustScan) |
| sd | sed | Finds and replaces text across files with simple, readable patterns. | Windows · macOS · Linux | Terminal | MIT | 2026-02 | Stable | [Download](https://github.com/chmln/sd/releases) | [GitHub](https://github.com/chmln/sd) |
| skim | fzf | A fast fuzzy finder for files, history and lists with an interactive terminal interface. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Download](https://github.com/skim-rs/skim/releases) | [GitHub](https://github.com/skim-rs/skim) |
| xh | curl | Sends web requests and downloads files from the terminal with friendly commands. | Windows · macOS · Linux | Terminal | MIT | 2026-11 | Stable | [Download](https://github.com/ducaale/xh/releases) | [GitHub](https://github.com/ducaale/xh) |
| zoxide | cd | Jumps to folders you use often by typing only part of their name. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Download](https://github.com/ajeetdsouza/zoxide/releases) | [GitHub](https://github.com/ajeetdsouza/zoxide) |

### Why choose it

- **bandwhich** — Per-process bandwidth usage at a glance.
- **bat** — Syntax highlighting and Git integration for cat.
- **bottom** — Graphical charts and mouse support in the terminal.
- **delta** — Side-by-side diffs with syntax highlighting.
- **dust** — Instant visual tree of the biggest folders.
- **eza** — Icons, Git status and colors for ls.
- **fd** — Simple syntax and smart defaults beat find.
- **Gelato** — Keeps your existing Scoop apps without reinstalling them.
- **GitUI** — Fast keyboard Git workflow without leaving the terminal.
- **gping** — Live latency graphs instead of scrolling ping text.
- **Kanata** — Powerful layers and home-row mods on all three platforms.
- **procs** — Readable output with tree view and sorting.
- **ripgrep** — Much faster than grep and respects ignore files.
- **RustScan** — Fast port discovery that hands results to Nmap.
- **sd** — Readable find-and-replace syntax instead of regex soup.
- **skim** — Fast fuzzy matching for files and shell history.
- **xh** — Friendlier syntax with colored, readable output.
- **zoxide** — Learns your habits and jumps with a few letters.

### Notes

- bandwhich has no tagged release since 2024-10; main-branch commits continue in 2026, so the latest fixes need a source build.
- eza documents Windows support, but some features are Unix-only.
- Gitui is pre-1.0; some Git operations are not covered.
- gping's root `Cargo.toml` omits an SPDX field; the `gping/Cargo.toml` member and `LICENSE` are MIT.
- Kanata has no official GUI: you configure a text file and run it from a terminal.
- RustScan's latest release is 2.4.1 (2025-02); development continues on the master branch.

Data checked: December 2026.

[Back to the catalog](../README.md)
