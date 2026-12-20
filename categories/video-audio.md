# Video and Audio

Editors, recorders, converters, and audio tools for everyday creative work.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Altered Audio Editor | Audacity / Adobe Audition | A multitrack audio editor built for podcast and voiceover work, with recording, cleanup effects and export. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-12 | Beta | [Website](https://thegcrn.com/altered-editor/) | [GitHub](https://github.com/geekcastradio/altered-audio-editor) |
| Cap | Loom | Records your screen, camera and microphone, then turns the result into a share link or a locally edited video. | Windows · macOS · Linux | GUI | AGPL-3.0-only | 2026-12 | Beta | [Website](https://cap.so/download) | [GitHub](https://github.com/CapSoftware/Cap) |
| Concat | CapCut | Edits video with multi-track cutting, auto-captions, effects, keyframes and 4K export, without watermarks or an account. | Windows · macOS · Linux · Mobile | GUI | AGPL-3.0-or-later | 2026-12 | Experimental | [Website](https://concatapp.com/) | [GitHub](https://github.com/jub0t/Concat) |
| EffectCraft | Adobe After Effects | A motion graphics and compositing studio with compositions, keyframes, effects, 3D cameras and a render queue. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Website](https://getartcraft.com/apps/effectcraft) | [GitHub](https://github.com/storytold/effectcraft) |
| FilmCraft | Adobe Premiere Pro / DaVinci Resolve | A professional video editor for cutting, color and sound, available on desktop and in the browser. | Windows · macOS · Linux · Web | GUI | MIT OR Apache-2.0 | 2026-12 | Beta | [Website](https://getartcraft.com/apps/filmcraft) | [GitHub](https://github.com/storytold/filmcraft) |
| fmx | HandBrake / Format Factory | Converts video, audio, images and PDF files between formats with a simple desktop window. | Windows · macOS · Linux | GUI | MIT OR Apache-2.0 | 2026-12 | Beta | [Website](https://sudopydev.vercel.app/tool/fmx) | [GitHub](https://github.com/sudo-py-dev/fmx) |
| Gyroflow | Adobe Premiere Pro Warp Stabilizer / Mercalli | Stabilizes shaky action-camera footage using gyroscope data, with lens correction and rolling-shutter removal. | Windows · macOS · Linux · Mobile | GUI | GPL-3.0-only | 2026-12 | Stable | [Website](https://gyroflow.xyz/) | [GitHub](https://github.com/gyroflow/gyroflow) |
| Kooha | OBS Studio / QuickTime screen recording | Records your screen, a window or a region to a video file with a few clicks. | Linux | GUI | GPL-3.0-or-later | 2026-11 | Stable | [Download](https://flathub.org/apps/io.github.seadve.Kooha) | [GitHub](https://github.com/SeaDve/Kooha) |
| ProWave | FL Studio / Logic Pro | A music-making studio with tracks, MIDI, a piano roll, mixer and built-in synth for recording songs. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-12 | Beta | [Website](https://fabox-os.github.io/Pro-Wave/) | [GitHub](https://github.com/fabox-os/Pro-Wave) |
| Venturi | Adobe Premiere Pro / iMovie | A minimal video editor for cutting and arranging picture and sound on a timeline, built for speed. | Linux · macOS | GUI | GPL-3.0-or-later | 2026-12 | Beta | [Website](https://venturivideo.github.io/Venturi/) | [GitHub](https://github.com/VenturiVideo/Venturi) |

### Why choose it

- **Altered Audio Editor** — Podcast-focused recording, voice cleanup and multitrack editing.
- **Cap** — Share links plus local editing for screen recordings.
- **Concat** — CapCut-style editing with no watermark or account.
- **EffectCraft** — After Effects-style compositing without a subscription.
- **FilmCraft** — Open-source editor with no subscription.
- **fmx** — One converter for video, audio, images and PDFs.
- **Gyroflow** — Gyro-based stabilization for shaky action-camera footage.
- **Kooha** — One-click recording without OBS setup.
- **ProWave** — Free DAW with built-in synth and no account.
- **Venturi** — Fast, focused editing with OpenTimelineIO import and export.

### Notes

- FilmCraft's browser version runs through WebAssembly.
- Cap's desktop app is open source, but share links, teams and hosting are a paid cloud service; its licensing mixes MIT and AGPL. Its `Cargo.toml` uses the non-SPDX identifier `AGPL-3.0`, and the AGPL LICENSE text has no "or later" clause, so it is catalogued as AGPL-3.0-only.
- Concat is a 0.2.x pre-1.0 release; expect missing CapCut features and rough edges.
- Gyroflow needs gyro metadata from supported cameras or external logs; it stabilizes clips rather than editing them.
- ProWave, fmx, and Altered Audio Editor are pre-1.0 releases.
- Altered Audio Editor changes often; keep backups of important recordings.
- EffectCraft is an ArtCraft alpha release and does not support After Effects project files or plug-ins.

Data checked: December 2026.

[Back to the catalog](../README.md)
