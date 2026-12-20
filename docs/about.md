# About Awesome Rust Alternatives

This catalog is for anyone who wants to try something different from the big-name apps: a media player, a photo editor, a file manager, a chat app, or a small tool that makes the computer nicer to use. Every entry is a real, working project with a public repository, an open-source license, and a download page you can visit. "Alternative" here means you can use it for the same everyday job, not that it is a perfect copy.

All 153 entries were checked in **December 2026**.

## Why Rust

- **Fast and responsive.** Rust programs are compiled to native code, so they can feel quick even on older computers.
- **Memory safe by design.** The language prevents many common classes of bugs without needing a garbage collector.
- **Small footprint.** Rust apps can be small and self-contained, and several here run comfortably on older machines.
- **No forced telemetry.** Many projects here collect no usage data by default, and several can work entirely offline.

Some apps use a Rust core together with a desktop framework such as Tauri, or an Electron shell around Rust networking code. The category notes say so when it matters for privacy or for how the app is built.

## How to read the detailed catalog

Each category page adds the facts that do not fit in the main list.

**Platforms** shows the systems the project officially supports: Windows, macOS, Linux, Web, or Mobile.

**Interface** is one of:

- **GUI** — a normal window with buttons and menus.
- **Terminal** — used by typing commands in a text window.
- **Both** — the app offers a graphical window and a command-line mode.

A few source pages on gitlab.gnome.org return 406 to command-line checkers but open normally in a browser.

**Maturity** is a rough guide, not a promise:

- **Experimental** — early software; expect rough edges and missing features.
- **Beta** — usable day to day, but still changing and may break between versions.
- **Stable** — released, widely used, and not carrying an alpha or beta warning.

**Why choose it** lists the practical reason each project stands out, in the project's own verified terms. If a project has no clear differentiator, it gets no bullet.

## Highlights

The ten most-starred projects in this catalog, checked in December 2026.

- **[RustDesk](https://github.com/rustdesk/rustdesk)** — Remote desktop access you can host yourself, with no mandatory account. *(Security and privacy)*
- **[Zed](https://github.com/zed-industries/zed)** — A fast collaborative code editor with AI assistance and multiplayer editing. *(Code editors)*
- **[PhotoCraft](https://github.com/storytold/photocraft)** — A native photo editor with layers, masks and real Photoshop PSD files. *(Image editing and design)*
- **[ripgrep](https://github.com/BurntSushi/ripgrep)** — Searches inside files and folders very fast while skipping ignored and binary files. *(Power users)*
- **[Alacritty](https://github.com/alacritty/alacritty)** — A fast GPU-accelerated terminal with no tabs or splits, configured by a text file. *(Terminals and shells)*
- **[Warp](https://github.com/warpdotdev/warp)** — A modern terminal window with built-in AI assistance and smarter command editing. *(Terminals and shells)*
- **[bat](https://github.com/sharkdp/bat)** — Shows file contents with syntax highlighting, line numbers and Git change markers. *(Power users)*
- **[Starship](https://github.com/starship/starship)** — A fast, customizable prompt that shows Git, language and runtime information in any shell. *(Terminals and shells)*
- **[Helix](https://github.com/helix-editor/helix)** — A modal terminal editor with multiple selections and built-in language servers. *(Code editors)*
- **[fd](https://github.com/sharkdp/fd)** — Finds files and folders by name using simple patterns and sensible defaults. *(Power users)*

## Inclusion criteria

The full criteria and the review process are in [contributing.md](../contributing.md). In short:

- The project is written mainly in Rust. Tauri, egui, Iced, Slint, and GTK-Rust apps count; a thin Rust helper inside a mostly web app does not.
- The source code is public and carries a clear open-source license.
- The project was active in the last 12 months, or is archived and explicitly stable or complete.
- It is a real alternative to a program non-technical people know, not a library or developer framework.
- Every fact comes from the project's repository, releases, or official site. Nothing is estimated or invented.

[Back to the catalog](../README.md)
