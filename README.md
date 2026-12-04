# RustAlternatives

A curated catalog of Rust-powered alternatives to the software people use every day.

This catalog is for anyone who wants to try something different from the big-name apps: a media player, a photo editor, a file manager, a chat app, or a small tool that makes the computer nicer to use. Every entry is a real, working project with a public repository, an open-source license, and a download page you can visit. "Alternative" here means you can use it for the same everyday job, not that it is a perfect copy.

All 143 entries were checked in **December 2026**.

## Why Rust

- **Fast and responsive.** Rust programs are compiled to native code, so they can feel quick even on older computers.
- **Memory safe by design.** The language prevents many common classes of bugs without needing a garbage collector.
- **Small footprint.** Rust apps can be small and self-contained, and several here run comfortably on older machines.
- **No forced telemetry.** Many projects here collect no usage data by default, and several can work entirely offline.

Some apps use a Rust core together with a desktop framework such as Tauri, or an Electron shell around Rust networking code. The category notes say so when it matters for privacy or for how the app is built.

## How to read this catalog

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

## Categories

| Category | Entries |
|---|---|
| ⌨️ [Terminals & shells](categories/terminals-shells.md) | 8 |
| ✏️ [Code editors](categories/code-editors.md) | 3 |
| 🗂️ [Terminal files & backups](categories/terminal-files-backups.md) | 6 |
| 🧰 [Power users](categories/power-users.md) | 17 |
| 📁 [Files & storage](categories/files-storage.md) | 7 |
| 🎵 [Music players](categories/music-players.md) | 7 |
| 📺 [Video, TV & media centres](categories/video-tv.md) | 6 |
| 🎞️ [Video & audio](categories/video-audio.md) | 10 |
| 🖼️ [Image editing & design](categories/image-editing-design.md) | 11 |
| 📄 [Office & documents](categories/office-documents.md) | 8 |
| 📧 [Mail & meetings](categories/mail-meetings.md) | 5 |
| 📚 [Notes & reading](categories/notes-reading.md) | 4 |
| 🌐 [Web tools](categories/web-tools.md) | 8 |
| 💬 [Messaging & communication](categories/messaging-communication.md) | 6 |
| 🎮 [Games & emulators](categories/games-emulators.md) | 9 |
| 🔒 [Security & privacy](categories/security-privacy.md) | 7 |
| 🖥️ [Desktop & customization](categories/desktop-customization.md) | 12 |
| ✨ [Everyday utilities](categories/everyday-utilities.md) | 9 |

## Contribute

This catalog is built by people who use these apps, and you do not need to write Rust to help. Corrections, new entries, and clearer descriptions are welcome.

1. **Pick a way to help.** Report a mistake, suggest a project, verify a stale entry, or write an entry yourself. See [Ways to help](CONTRIBUTING.md#ways-to-help).
2. **Check what qualifies.** The project needs a public repository, a clear open-source license, real activity, and a plain everyday purpose. See [What qualifies](CONTRIBUTING.md#what-qualifies).
3. **Find the right category.** Choose the page that matches the app's main job, not the technology behind it. See [Choose the right category](CONTRIBUTING.md#choose-the-right-category).
4. **Add the entry.** Follow the row, bullet, and notes format, then update the category count and the total. See [Add a project step by step](CONTRIBUTING.md#add-a-project-step-by-step).
5. **Run the checks and open a pull request.** One entry per pull request keeps review simple. See [Run the checks](CONTRIBUTING.md#run-the-checks).

You can also send a correction without touching any code: open an issue with the page, the entry, and what is wrong. [CONTRIBUTING.md](CONTRIBUTING.md) explains the format, the checks, and the review process. Every proposal needs a public repository, a confirmed license, a working download link, and a quick check that the app still runs.

## Highlights

The ten most-starred projects in this catalog, checked in December 2026.

- **[RustDesk](https://github.com/rustdesk/rustdesk)** — Remote desktop access you can host yourself, with no mandatory account. *(Security & privacy)*
- **[Zed](https://github.com/zed-industries/zed)** — A fast collaborative code editor with AI assistance and multiplayer editing. *(Code editors)*
- **[PhotoCraft](https://github.com/storytold/photocraft)** — A native photo editor with layers, masks and real Photoshop PSD files. *(Image editing & design)*
- **[ripgrep](https://github.com/BurntSushi/ripgrep)** — Searches inside files and folders very fast while skipping ignored and binary files. *(Power users)*
- **[Alacritty](https://github.com/alacritty/alacritty)** — A fast GPU-accelerated terminal with no tabs or splits, configured by a text file. *(Terminals & shells)*
- **[bat](https://github.com/sharkdp/bat)** — Shows file contents with syntax highlighting, line numbers and Git change markers. *(Power users)*
- **[Starship](https://github.com/starship/starship)** — A fast, customizable prompt that shows Git, language and runtime information in any shell. *(Terminals & shells)*
- **[Helix](https://github.com/helix-editor/helix)** — A modal terminal editor with multiple selections and built-in language servers. *(Code editors)*
- **[fd](https://github.com/sharkdp/fd)** — Finds files and folders by name using simple patterns and sensible defaults. *(Power users)*
- **[Yazi](https://github.com/sxyazi/yazi)** — A fast terminal file manager with previews, tabs and asynchronous operations. *(Terminal files & backups)*

## Inclusion criteria

- The project is written mainly in Rust. Tauri, egui, Iced, Slint, and GTK-Rust apps count; a thin Rust helper inside a mostly web app does not.
- The source code is public and carries a clear open-source license.
- The project was active in the last 12 months, or is archived and explicitly stable or complete.
- It is a real alternative to a program non-technical people know, not a library or developer framework.
- Graphical apps are preferred. Terminal tools get their own sections (Terminals & shells, Terminal files & backups), CLI utilities live in Power users, and a terminal-interface (TUI) editor may sit in its subject section, such as Code editors.
- The December 2026 expansion prioritised projects with 2,000 or more GitHub stars.
- Every fact comes from the project's repository, releases, or official site. Nothing is estimated or invented.

## License

This catalog is released under the MIT License. See [LICENSE](LICENSE) for the full text.

Data checked: December 2026.
