# 🎬 Streaming & multimedia

Players and media centers for music, films, live TV, and home servers.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Fred TV | IPTV Smarters / Smart TV apps | Plays live TV from IPTV playlists with recording, favourites and remote-control navigation on TV and desktop. | Windows · macOS · Linux · Mobile | GUI | GPL-2.0-only | 2026-06 | Stable | [Download](https://flathub.org/apps/dev.fredol.open-tv) | [GitHub](https://github.com/Fredolx/open-tv) |
| Gelly | Spotify / Plex | Plays music from your Jellyfin or Navidrome home server, with offline mode, lyrics and smart playlists. | Linux | GUI | GPL-3.0-only | 2026-12 | Stable | [Download](https://flathub.org/en/apps/io.m51.Gelly) | [GitHub](https://github.com/Fingel/gelly) |
| Glide | VLC / QuickTime Player | A simple video and audio player for local and network files, with a clean, lightweight window. | Linux · macOS | GUI | MIT | 2026-11 | Beta | [Download](https://flathub.org/apps/net.base_art.Glide) | [GitHub](https://github.com/philn/glide) |
| Kopuz | Spotify / iTunes | Plays your own music collection and streams from Spotify, YouTube Music, SoundCloud or a home media server in one library. | Windows · macOS · Linux · Mobile | GUI | EUPL-1.2 | 2026-12 | Stable | [Website](https://kopuz.moe) | [GitHub](https://github.com/Kopuz-org/kopuz) |
| Rune | iTunes / Windows Media Player | A music player for your own collection with automatic recommendations, smart playlists and a classic media-player look. | Windows · macOS · Linux · Mobile | GUI | MPL-2.0 | 2026-12 | Stable | [Website](https://rune.not.ci) | [GitHub](https://github.com/Losses/rune) |
| Soia | VLC / PotPlayer | Plays local and network videos with HDR, Dolby Vision on Windows and macOS, plus casting and a phone remote. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-11 | Beta | [Download](https://github.com/FengZeng/soia/releases) | [GitHub](https://github.com/FengZeng/soia) |
| Tsukimi | Netflix / Plex | Connects to your Jellyfin home media server and plays films, series and music in a native desktop window. | Linux | GUI | GPL-3.0-only | 2026-11 | Stable | [Download](https://flathub.org/apps/details/moe.tsuna.tsukimi) | [GitHub](https://github.com/tsukinaha/tsukimi) |
| ytm-rs | YouTube Music / Pear Desktop | A native YouTube Music desktop player with synced karaoke lyrics, downloads, an equalizer and themes, without a browser engine. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-12 | Beta | [Download](https://github.com/grapedjuice/ytm-rs/releases/latest) | [GitHub](https://github.com/grapedjuice/ytm-rs) |

### Why choose it

- **Fred TV** — Records live channels and works with a TV remote.
- **Gelly** — Offline listening and smart playlists for home servers.
- **Glide** — Minimal GTK player, lighter than VLC.
- **Kopuz** — One library for local files and several streaming services.
- **Rune** — Recommendations and smart playlists without ads or tracking.
- **Soia** — Dolby Vision and casting in an mpv-based player.
- **Tsukimi** — Native Jellyfin client with embedded mpv playback.
- **ytm-rs** — Native playback at about 130 MB, without a browser engine.

### Notes

- Rune lists iOS support, but its release downloads do not include an iOS build.
- Soia's Linux build runs only on Wayland.
- Fred TV needs mpv, ffmpeg, and yt-dlp installed outside its Flatpak and Windows builds.
- Rune's source is MPL-2.0, but its official builds require a paid licence (from about $10); even self-built copies need a licence for community access.
- Kopuz's Spotify playback needs Spotify Premium and a one-time setup.
- ytm-rs is an unofficial YouTube Music client; changes on YouTube's side can affect playback or sign-in, and some songs need a signed-in account or Premium.

Data checked: December 2026.

[Back to the catalog](../README.md)
