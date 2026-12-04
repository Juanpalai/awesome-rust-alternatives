# Notes and Reading

Note-taking apps and ebook readers for writing, sketching and reading.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| NoteCraft | Microsoft OneNote | A notebook app that keeps sections, pages, pictures and attachments as ordinary files you can sync yourself. | Windows · Linux | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://notecraft.cloud/) | [GitHub](https://github.com/AlienTechSoftware/notecraft) |
| Quiet | Notion / Apple Notes | A local notes app that stores every note as a Markdown or rich-text file in ordinary folders, with boards and databases. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Website](https://quiet.md/) | [GitHub](https://github.com/s1dashu/quiet-md) |
| Readest | Amazon Kindle / Apple Books | An ebook reader for EPUB and PDF books with highlights, notes, translation, text-to-speech and sync across devices. | Windows · macOS · Linux · Mobile · Web | GUI | AGPL-3.0-only | 2026-12 | Beta | [Website](https://readest.com) | [GitHub](https://github.com/readest/readest) |
| Rnote | Microsoft OneNote / GoodNotes | A drawing and handwriting app for notes, sketches and annotating PDFs on a tablet or computer. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-11 | Beta | [Website](https://rnote.flxzt.net/) | [GitHub](https://github.com/flxzt/rnote) |

### Why choose it

- **NoteCraft** — Notebooks stored as plain folders and files.
- **Quiet** — Notes are plain files with no account required.
- **Readest** — EPUB and PDF reading with sync and annotations.
- **Rnote** — Pressure-sensitive pen input and PDF annotation.

### Notes

- NoteCraft stores notebooks as ordinary folders rather than in a cloud notebook.
- Quiet is beta software changing quickly, and its Linux build is labelled experimental.
- Readest is a Tauri v2 shell with a TypeScript/Next.js interface; Rust handles native integration. Windows builds need the Edge WebView2 runtime. Its `Cargo.toml` uses the non-SPDX identifier `AGPL-3.0`, and the LICENSE text has no "or later" clause, so it is catalogued as AGPL-3.0-only.

Data checked: December 2026.

[Back to the catalog](../README.md)
