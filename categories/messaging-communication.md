# Messaging and Communication

Chat, calls, and direct file transfer. This is a short list: few mature Rust chat clients exist today, so we list only the six that met the bar.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Dorion | Discord | A small Discord client with themes, plugins and multiple profiles that uses fewer resources than the official app. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-11 | Stable | [Download](https://github.com/SpikeHD/Dorion/releases/latest) | [GitHub](https://github.com/SpikeHD/Dorion) |
| Flying Carpet | Apple AirDrop | Sends files directly between phones and computers over nearby Wi-Fi, with no internet or account needed. | Windows · macOS · Linux · Mobile | GUI | GPL-3.0-only | 2026-10 | Stable | [Download](https://github.com/spieglt/FlyingCarpet/releases/latest) | [GitHub](https://github.com/spieglt/FlyingCarpet) |
| Fractal | WhatsApp / Telegram | A desktop chat app for the Matrix network with rooms, direct messages and file sharing. | Linux | GUI | GPL-3.0-or-later | 2026-12 | Stable | [Download](https://flathub.org/apps/org.gnome.Fractal) | [GitLab](https://gitlab.gnome.org/World/fractal) |
| Halloy | Discord | A desktop IRC chat client for joining public channels and talking with communities in real time. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-12 | Stable | [Download](https://halloy.chat/installation.html) | [GitHub](https://github.com/squidowl/halloy) |
| RusTone | Skype | A desktop phone app for making voice and video calls through a home or office phone service. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-11 | Experimental | [Download](https://github.com/itsyourap/RusTone/releases/latest) | [GitHub](https://github.com/itsyourap/RusTone) |
| rusty-teams | Microsoft Teams | An unofficial desktop app for Microsoft Teams that signs in with your work account and offers chats, teams and meetings. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Website](https://rusty-teams.app/) | [GitHub](https://github.com/danieldaeschle/rusty-teams) |
| Serein | Discord | An unofficial desktop app for Discord with servers, threads, voice calls and screen sharing. | Windows · macOS · Linux | GUI | MIT OR Apache-2.0 | 2026-12 | Experimental | [Download](https://github.com/ViceVerse-cz/Serein/releases) | [GitHub](https://github.com/ViceVerse-cz/Serein) |
| ZapFast | WhatsApp Desktop | A native WhatsApp desktop client that links to your phone and keeps chats, media and history on your computer. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Download](https://zapfast.rocks/download/) | [GitHub](https://github.com/crmne/zapfast) |

### Why choose it

- **Dorion** — Much smaller footprint than the official Discord app.
- **Flying Carpet** — Works without internet, accounts or cloud.
- **Fractal** — Native Matrix client with encryption support.
- **Halloy** — Fast native client with modern IRC features.
- **RusTone** — Native SIP calling with contacts and presence.
- **rusty-teams** — Native app; no app registration needed for work accounts.
- **Serein** — Native app instead of Electron, with published benchmarks.
- **ZapFast** — Native egui client with no Electron or WebView.

### Notes

- Dorion is an unofficial client; Discord may treat third-party clients as a terms violation. Its `Cargo.toml` leaves the license field empty even though the LICENSE file is GPLv3.
- Fractal is Linux-only and needs a Matrix account.
- RusTone is very new, with a small user base, and needs a SIP phone account.
- Halloy connects to IRC, a public chat network, not a private messenger.
- ZapFast is also unofficial: it links as a WhatsApp companion device and may fall outside WhatsApp's terms.
- Unofficial client that uses the same web APIs as Teams, which can change. Linux needs Wayland and a browser installed; calls and meetings are unstable; macOS is Apple Silicon only and not notarized, so macOS asks you to allow the first launch.
- Unofficial Discord client with nightly builds only. Its README warns that using it may break Discord's rules and risk account termination. Linux screen sharing is unverified, and live Discord and audio testing is incomplete.

Data checked: December 2026.

[Back to the catalog](../README.md)
