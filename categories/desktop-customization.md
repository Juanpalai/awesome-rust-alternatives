# 🖥️ Desktop & customization

Desktop shells, window managers, bars, launchers, widgets, and desktop utilities.

| Rust alternative | Replaces | What it does | Platforms | Interface | License | Last activity | Maturity | Download | Repo |
|---|---|---|---|---|---|---|---|---|---|
| Anyrun | Windows Start search / Spotlight | A pop-up launcher that finds apps, runs commands and shows results while you type. | Linux | GUI | GPL-3.0-only | 2026-11 | Beta | [Download](https://github.com/Kirottu/anyrun/releases) | [GitHub](https://github.com/Kirottu/anyrun) |
| COSMIC Desktop | Windows desktop / GNOME | A complete Linux desktop with its own panel, launcher, file manager, settings and window management. | Linux | GUI | GPL-3.0-only | 2026-12 | Stable | [Website](https://system76.com/cosmic) | [GitHub](https://github.com/pop-os/cosmic-epoch) |
| Eww | Rainmeter / Windows widgets | Builds custom desktop bars and widgets that show weather, battery, music and other live information. | Linux | GUI | MIT | 2026-07 | Beta | [Website](https://elkowar.github.io/eww) | [GitHub](https://github.com/elkowar/eww) |
| GlazeWM | FancyZones / Windows Snap | A tiling window manager for Windows that arranges open windows automatically and moves them with keyboard commands. | Windows | GUI | GPL-3.0-only | 2026-04 | Stable | [Download](https://github.com/glzr-io/glazewm/releases) | [GitHub](https://github.com/glzr-io/glazewm) |
| Ironbar | Windows taskbar / Waybar | A customizable bar for Linux desktops with app launchers, clock, battery, volume and workspace controls. | Linux | GUI | MIT | 2026-12 | Beta | [Website](https://ironb.ar) | [GitHub](https://github.com/JakeStanger/ironbar) |
| Lan Mouse | Synergy | Shares one mouse and keyboard between several computers over the local network, with encrypted traffic and a desktop window. | Windows · macOS · Linux | GUI | GPL-3.0-or-later | 2026-10 | Beta | [Download](https://github.com/feschber/lan-mouse/releases) | [GitHub](https://github.com/feschber/lan-mouse) |
| LeftWM | Windows Snap / i3 | A lightweight window manager that arranges windows automatically in tiles instead of stacking them. | Linux | GUI | MIT | 2026-11 | Beta | [Website](https://leftwm.org) | [GitHub](https://github.com/leftwm/leftwm) |
| Niri | Windows Snap layouts / GNOME | A window manager where windows sit in scrolling columns, so nothing overlaps or gets hidden. | Linux | GUI | GPL-3.0-or-later | 2026-12 | Beta | [Website](https://niri-wm.github.io/niri/Getting-Started.html) | [GitHub](https://github.com/niri-wm/niri) |
| OpenLogi | Logitech Options+ | Configures Logitech mice, keyboards and webcams with button remapping, DPI, scroll and lighting settings, stored locally. | Windows · macOS · Linux | GUI | MIT OR Apache-2.0 | 2026-12 | Beta | [Download](https://github.com/AprilNEA/OpenLogi/releases) | [GitHub](https://github.com/AprilNEA/OpenLogi) |
| Paneru | Rectangle / Windows Snap | A tiling window manager for Mac that arranges windows automatically as you open them. | macOS | GUI | MIT | 2026-12 | Beta | [Website](https://github.com/karinushka/paneru) | [GitHub](https://github.com/karinushka/paneru) |
| Seelen UI | StartAllBack / Windows shell | A replacement desktop shell for Windows with its own taskbar, dock, app launcher, notification flyouts and widget system. | Windows | GUI | AGPL-3.0-or-later | 2026-12 | Stable | [Download](https://github.com/eythaann/Seelen-UI/releases) | [GitHub](https://github.com/eythaann/Seelen-UI) |
| Walker | Spotlight / Windows Start search | A fast pop-up launcher for apps, files, calculations and system actions, with themes and plugins. | Linux | GUI | GPL-3.0-only | 2026-12 | Stable | [Download](https://github.com/abenz1267/walker/releases) | [GitHub](https://github.com/abenz1267/walker) |

### Why choose it

- **Anyrun** — Plugin-based launcher with custom themes.
- **COSMIC Desktop** — Complete Rust desktop with tiling windows and built-in apps.
- **Eww** — Highly customizable widgets driven by shell scripts.
- **GlazeWM** — i3-style automatic tiling for Windows, configured in YAML.
- **Ironbar** — Single config file with many built-in modules.
- **Lan Mouse** — Software KVM with DTLS encryption and a GTK frontend.
- **LeftWM** — Automatic tiling with themes and multi-monitor support.
- **Niri** — Scrollable columns keep every window visible without overlap.
- **OpenLogi** — Native alternative to Logitech's account-based Options+ app.
- **Paneru** — Keyboard-driven tiling for macOS with multiple layouts.
- **Seelen UI** — Full shell replacement with themes, widgets and 70+ languages.
- **Walker** — Themeable launcher with many built-in providers.

### Notes

- Eww's latest tagged release is from 2024, though development commits continued into 2026.
- Ironbar, Anyrun, Walker, and Niri are Wayland-only; LeftWM is X11-only.
- Paneru requires accessibility permissions; install it with cargo, Homebrew or Nix; there is no app bundle.
- GlazeWM's latest commit is from April 2026 and its latest release is from March 2026. Its `Cargo.toml` uses the non-SPDX identifier `GPL-3`, and the LICENSE text has no "or later" clause, so it is catalogued as GPL-3.0-only.
- Lan Mouse publishes continuous `main-*` builds; the last tagged stable is v0.11.0 (2026-06-12). It and Oink are both software KVMs: Lan Mouse covers Windows, macOS and Linux with DTLS encryption, while Oink covers Windows and macOS with clipboard and audio sharing.
- OpenLogi is pre-1.0; its README warns that features and configuration may still change.
- Seelen UI is Windows 10/11 only and replaces Explorer's shell components.

Data checked: December 2026.

[Back to the catalog](../README.md)
