# Security and Privacy

Password, privacy, remote access, and network tools.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Airgorah | Aircrack-ng | A graphical Wi-Fi auditing tool that scans nearby networks, captures handshakes and tests access-point passwords on your own networks. | Linux | GUI | MIT | 2026-12 | Beta | [Download](https://github.com/martin-olivier/airgorah/releases) | [GitHub](https://github.com/martin-olivier/airgorah) |
| EasyTier | Hamachi | A mesh networking app that links computers into a private virtual network for gaming, file sharing or remote access. | Windows · macOS · Linux · Mobile | GUI | LGPL-3.0-only | 2026-12 | Stable | [Download](https://easytier.cn/en/guide/installation_gui.html) | [GitHub](https://github.com/EasyTier/EasyTier) |
| GP Connect | Palo Alto GlobalProtect | A desktop client for GlobalProtect VPN portals with browser single sign-on, MFA, tray controls and per-app proxy mode. | Windows · macOS · Linux | GUI | GPL-3.0-only | 2026-11 | Stable | [Download](https://github.com/yuezk/GlobalProtect-openconnect/releases) | [GitHub](https://github.com/yuezk/GlobalProtect-openconnect) |
| Mullvad VPN | NordVPN | A privacy-focused VPN app that hides your internet address and location without requiring an email account. | Windows · macOS · Linux · Mobile | GUI | GPL-3.0-or-later | 2026-12 | Stable | [Download](https://mullvad.net/en/download/vpn/) | [GitHub](https://github.com/mullvad/mullvadvpn-app) |
| Rowel | 1Password | A password manager that keeps passwords, passkeys, cards and IDs in an encrypted vault stored only on your devices. | Windows · macOS · Linux · Mobile | GUI | GPL-3.0-only | 2026-12 | Stable | [Website](https://rowel.app) | [GitHub](https://github.com/fwdai/rowel) |
| RustDesk | TeamViewer | A remote desktop app that lets you view and control another computer, with optional self-hosting instead of a company cloud. | Windows · macOS · Linux · Mobile | GUI | AGPL-3.0-only | 2026-12 | Stable | [Download](https://rustdesk.com/download) | [GitHub](https://github.com/rustdesk/rustdesk) |
| Sniffnet | GlassWire | A network monitor that shows which applications connect to the internet and where their traffic is going. | Windows · macOS · Linux | GUI | MIT OR Apache-2.0 | 2026-11 | Stable | [Download](https://sniffnet.app/download) | [GitHub](https://github.com/GyulyVGC/sniffnet) |

### Why choose it

- **Airgorah** — GTK4 interface over aircrack-ng style Wi-Fi auditing.
- **EasyTier** — Free virtual LAN without a central server.
- **GP Connect** — Independent client with SSO and no vendor app.
- **Mullvad VPN** — No email sign-up; open-source client.
- **Rowel** — Local-first vault with no account or subscription.
- **RustDesk** — Self-hostable remote access with no mandatory account.
- **Sniffnet** — Clear traffic charts with no account required.

### Notes

- Mullvad VPN is a Rust networking core with an Electron front end.
- RustDesk uses a Flutter interface over a Rust core.
- EasyTier needs administrator rights to create a virtual network.
- Airgorah is Linux only, needs root for monitor mode, and is meant for networks you own.
- GP Connect is an unofficial client, not affiliated with Palo Alto Networks. Its `Cargo.toml` uses the non-SPDX identifier `GPL-3.0`, and the LICENSE text has no "or later" clause, so it is catalogued as GPL-3.0-only.

Data checked: December 2026.

[Back to the catalog](../README.md)
