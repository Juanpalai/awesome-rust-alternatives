# Music Players

Native players for local libraries, streaming services and home servers.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Gelly | Spotify / Plex | Plays music from your Jellyfin or Navidrome home server, with offline mode, lyrics and smart playlists. | Linux | GUI | GPL-3.0-only | 2026-12 | Stable | [Download](https://flathub.org/en/apps/io.m51.Gelly) | [GitHub](https://github.com/Fingel/gelly) |
| Kopuz | Spotify / iTunes | Plays your own music collection and streams from Spotify, YouTube Music, SoundCloud or a home media server in one library. | Windows · macOS · Linux · Mobile | GUI | EUPL-1.2 | 2026-12 | Stable | [Website](https://kopuz.moe) | [GitHub](https://github.com/Kopuz-org/kopuz) |
| LastWave Desktop | YouTube Music | An unofficial desktop app for YouTube Music with synced lyrics, playlists and a music library. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-12 | Stable | [Website](https://lastwave.clashprojects.in/) | [GitHub](https://github.com/Clash-Projects/LastWave-Desktop) |
| limusic | YouTube Music | An unofficial desktop app for YouTube Music with playlists, lyrics and listening statistics kept on your device. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-12 | Stable | [Website](https://limusic.app/) | [GitHub](https://github.com/SimoHypers/limusic) |
| Psst | Spotify | A fast native Spotify player with playlists, search and playback through librespot, without Electron or a web view. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Download](https://github.com/jpochyla/psst/releases/latest) | [GitHub](https://github.com/jpochyla/psst) |
| Rune | iTunes / Windows Media Player | A music player for your own collection with automatic recommendations, smart playlists and a classic media-player look. | Windows · macOS · Linux · Mobile | GUI | MPL-2.0 | 2026-12 | Stable | [Website](https://rune.not.ci) | [GitHub](https://github.com/Losses/rune) |
| Sonora | Spotify / Apple Music / Deezer | Plays music from Spotify, Apple Music, Tidal, Deezer and YouTube plus local files and home servers in one native window. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-12 | Beta | [Website](https://sonorahq.org/) | [GitHub](https://github.com/sonorahq/sonora) |
| Spotifast | Spotify | A lightweight native Spotify client with library, search, queue, visualizers and Spotify Connect playback, without an embedded browser. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Website](https://spotifast.rocks/download/) | [GitHub](https://github.com/crmne/spotifast) |
| spotify-player | Spotify | A music player for Spotify that runs inside a terminal window, with playlists, search and streaming. | Windows · macOS · Linux | Terminal | MIT | 2026-11 | Beta | [Download](https://github.com/aome510/spotify-player/releases) | [GitHub](https://github.com/aome510/spotify-player) |
| ytm-rs | YouTube Music / Pear Desktop | A native YouTube Music desktop player with synced karaoke lyrics, downloads, an equalizer and themes, without a browser engine. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-12 | Beta | [Download](https://github.com/grapedjuice/ytm-rs/releases/latest) | [GitHub](https://github.com/grapedjuice/ytm-rs) |

### Why choose it

- **Gelly** — Offline listening and smart playlists for home servers.
- **Kopuz** — One library for local files and several streaming services.
- **LastWave Desktop** — Synced lyrics and community plugins in a desktop music app.
- **limusic** — No ads in the audio and no bundled web browser.
- **Psst** — Tiny native player with no Electron or web view.
- **Rune** — Recommendations and smart playlists without ads or tracking.
- **Sonora** — Several streaming services and local files in one window.
- **Spotifast** — Native Spotify client with Connect and no browser engine.
- **spotify-player** — Streams Spotify directly from the terminal.
- **ytm-rs** — Native playback at about 130 MB, without a browser engine.

### Notes

- Kopuz's Spotify playback needs Spotify Premium and a one-time setup.
- Psst has had no tagged release since June 2025, though commits continue to December 2026; Spotify Premium is required.
- Rune lists iOS support, but its release downloads do not include an iOS build.
- Rune's source is MPL-2.0, but its official builds require a paid license (from about $10); even self-built copies need a license for community access.
- Sonora is an unofficial client; each service needs its own account and subscription, and there is no mobile build.
- Spotifast is an unofficial client, and playback needs Spotify Premium.
- ytm-rs is an unofficial YouTube Music client; changes on YouTube's side can affect playback or sign-in, and some songs need a signed-in account or Premium.
- Unofficial client, not affiliated with YouTube. Signing in to YouTube Music enables library sync. Tauri app (Rust plus Svelte).
- Unofficial client. The macOS build is for Apple Silicon only; Intel Macs must build it from source. A native v2 line is still in alpha.
- Unofficial client built on librespot; runs in a terminal window and needs a Spotify Premium account.

Data checked: December 2026.

[Back to the catalog](../README.md)
