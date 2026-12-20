# Image Editing and Design

Viewers, editors, and design tools for photos and graphics.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| DesignCraft | Adobe InDesign | A desktop publishing and page-layout editor for posters, brochures and other print documents. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://getartcraft.com/apps/designcraft) | [GitHub](https://github.com/storytold/designcraft) |
| Fotema | Apple Photos / Google Photos | A photo gallery that sorts your pictures into albums and finds faces, all stored on your own computer. | Linux | GUI | GPL-3.0-or-later | 2026-11 | Stable | [Download](https://flathub.org/apps/app.fotema.Fotema) | [GitHub](https://github.com/blissd/fotema) |
| Graphite | Adobe Illustrator / Inkscape | A browser-based vector and raster design app for drawing logos, illustrations and layouts with layers and a node editor. | Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://editor.graphite.art) | [GitHub](https://github.com/GraphiteEditor/Graphite) |
| Lap | Apple Photos / Google Photos | A private photo manager that organizes large local photo folders and searches them with on-device AI. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-12 | Beta | [Website](https://julyx10.github.io/lap/) | [GitHub](https://github.com/julyx10/lap) |
| LightCraft | Adobe Lightroom | A non-destructive photo library and raw developer for culling, editing, keywording and exporting large photo collections. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://getartcraft.com/apps/lightcraft) | [GitHub](https://github.com/storytold/lightcraft) |
| Loupe | Windows Photos / Eye of GNOME | A simple image viewer for looking at photos, with crop, rotate and flip tools built in. | Linux | GUI | GPL-3.0-or-later | 2026-12 | Stable | [Download](https://flathub.org/apps/org.gnome.Loupe) | [GitLab](https://gitlab.gnome.org/GNOME/loupe) |
| Oculante | IrfanView / Windows Photo Viewer | A fast image viewer and light editor for opening, comparing and touching up pictures in many formats. | Windows · macOS · Linux | GUI | MIT | 2026-11 | Beta | [Download](https://github.com/woelper/oculante/releases) | [GitHub](https://github.com/woelper/oculante) |
| OpenPencil | Figma / Pencil | An AI-assisted vector design tool for UI screens and illustrations, with Figma import and code export. | Windows · macOS · Linux · Web | GUI | MIT | 2026-11 | Beta | [Website](https://op.zseven.tech/) | [GitHub](https://github.com/ZSeven-W/openpencil) |
| PaintFE | Paint.NET / Adobe Photoshop | A lightweight paint and photo editor with layers, brushes, filters and animation, shipped as a portable app. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Stable | [Website](https://www.paintfe.com) | [GitHub](https://github.com/kylejckson/PaintFE) |
| PhotoCraft | Adobe Photoshop | A native photo editor with layers, masks, adjustment layers, type, vectors and Photoshop PSD files, written entirely in Rust. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://getartcraft.com/apps/photocraft) | [GitHub](https://github.com/storytold/photocraft) |
| RapidRAW | Adobe Lightroom | A photo editor for RAW camera files that keeps your original files untouched and includes a searchable photo library. | Windows · macOS · Linux · Mobile | GUI | AGPL-3.0-only | 2026-12 | Stable | [Website](https://getrapidraw.com) | [GitHub](https://github.com/CyberTimon/RapidRAW) |
| VectorCraft | Adobe Illustrator | A vector illustration app for drawing logos, icons and artwork with paths, shapes, gradients and SVG files. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://getartcraft.com/apps/vectorcraft) | [GitHub](https://github.com/storytold/vectorcraft) |

### Why choose it

- **DesignCraft** — Page layout and print work in a native app.
- **Fotema** — Face recognition and albums without a cloud account.
- **Graphite** — Runs in the browser with no install or account.
- **Lap** — No cloud account, on-device photo search.
- **LightCraft** — Non-destructive raw edits with a local photo library.
- **Loupe** — Fast, GPU-accelerated and part of GNOME.
- **Oculante** — Small, fast viewer with basic editing tools.
- **OpenPencil** — Figma-style vector design with code export and a native binary.
- **PaintFE** — Portable single executable with no install needed.
- **PhotoCraft** — Real layered PSD files and familiar Photoshop-style tools.
- **RapidRAW** — Non-destructive RAW editing with a built-in photo library.
- **VectorCraft** — Native vector drawing that also runs in the browser.

### Notes

- Graphite is a web app in alpha, with its Rust core compiled to WebAssembly.
- Lap and Fotema keep photo libraries on your own computer; neither syncs to a cloud account.
- PhotoCraft, LightCraft, VectorCraft and DesignCraft are ArtCraft alpha releases; DesignCraft is pre-alpha, so expect missing features and rough edges.
- OpenPencil is a 0.8.x AI-first release; its Figma import runs through the CLI and file fidelity is not documented.
- RapidRAW is a Tauri app (Rust plus TypeScript). The mobile version is for Android.

Data checked: December 2026.

[Back to the catalog](../README.md)
