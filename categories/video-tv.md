# Video, TV and Media Centres

Players and media centres for films, live TV, cloud gaming and home servers.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Fred TV | IPTV Smarters / Smart TV apps | Plays live TV from IPTV playlists with recording, favourites and remote-control navigation on TV and desktop. | Windows · macOS · Linux · Mobile | GUI | GPL-2.0-only | 2026-06 | Stable | [Download](https://flathub.org/apps/dev.fredol.open-tv) | [GitHub](https://github.com/Fredolx/open-tv) |
| Glide | VLC / QuickTime Player | A simple video and audio player for local and network files, with a clean, lightweight window. | Linux · macOS | GUI | MIT | 2026-11 | Beta | [Download](https://flathub.org/apps/net.base_art.Glide) | [GitHub](https://github.com/philn/glide) |
| OpenNOW | NVIDIA GeForce NOW | A community desktop client for GeForce NOW cloud gaming with a controller-friendly console layout and a native Rust streaming engine. | Windows · macOS · Linux · Mobile | GUI | MIT | 2026-11 | Beta | [Download](https://github.com/OpenCloudGaming/OpenNOW/releases/latest) | [GitHub](https://github.com/OpenCloudGaming/OpenNOW) |
| Soia | VLC / PotPlayer | Plays local and network videos with HDR, Dolby Vision on Windows and macOS, plus casting and a phone remote. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-11 | Beta | [Download](https://github.com/FengZeng/soia/releases) | [GitHub](https://github.com/FengZeng/soia) |
| Stream-Tube | YouTube / FreeTube | A native YouTube client that plays videos without a browser, with SponsorBlock, DeArrow and Return YouTube Dislike built in. | Windows · Linux | GUI | MIT | 2026-12 | Beta | [Download](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases/latest) | [GitHub](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop) |
| Tsukimi | Netflix / Plex | Connects to your Jellyfin home media server and plays films, series and music in a native desktop window. | Linux | GUI | GPL-3.0-only | 2026-11 | Stable | [Download](https://flathub.org/apps/details/moe.tsuna.tsukimi) | [GitHub](https://github.com/tsukinaha/tsukimi) |

### Why choose it

- **Fred TV** — Records live channels and works with a TV remote.
- **Glide** — Minimal GTK player, lighter than VLC.
- **OpenNOW** — GeForce NOW with a controller-friendly console layout.
- **Soia** — Dolby Vision and casting in an mpv-based player.
- **Stream-Tube** — Ad-free YouTube playback without a browser tab.
- **Tsukimi** — Native Jellyfin client with embedded mpv playback.

### Notes

- Fred TV needs mpv, ffmpeg, and yt-dlp installed outside its Flatpak and Windows builds.
- OpenNOW is unofficial and needs a GeForce NOW account; its Qt desktop app is still marked as under development.
- Soia's Linux build runs only on Wayland.
- Stream-Tube is a very new single-maintainer project from November 2026, with no macOS build. It is an unofficial client; YouTube-side changes can break playback or sign-in.

Data checked: December 2026.

[Back to the catalog](../README.md)
