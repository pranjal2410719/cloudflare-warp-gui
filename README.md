<div align="center">

# ⚡ Cloudflare WARP Linux GUI

**An industry-grade, responsive, and minimalist desktop client for Cloudflare WARP on Linux.**  
Built natively with **GTK 4**, **Libadwaita**, and low-level **Cairo 2D vector graphics**.

[![CI / Build & Validate](https://github.com/pranjal2410719/cloudflare-warp-gui/actions/workflows/ci.yml/badge.svg)](https://github.com/pranjal2410719/cloudflare-warp-gui/actions)
[![Release](https://img.shields.io/github/v/release/pranjal2410719/cloudflare-warp-gui?style=for-the-badge&color=F6821F)](https://github.com/pranjal2410719/cloudflare-warp-gui/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Author: Pranjal Yadav](https://img.shields.io/badge/Author-Pranjal%20Yadav-orange?style=for-the-badge&logo=github)](https://github.com/pranjal2410719)
[![Platform](https://img.shields.io/badge/Platform-Linux%20(Ubuntu%20%7C%20Debian%20%7C%20Fedora%20%7C%20Arch)-blue?style=for-the-badge&logo=linux)](https://github.com/pranjal2410719/cloudflare-warp-gui)
[![GTK4](https://img.shields.io/badge/UI-GTK4%20%2B%20Libadwaita-4a90d9?style=for-the-badge&logo=gnome)](https://gnome.pages.gitlab.gnome.org/libadwaita/)
[![Stars](https://img.shields.io/github/stars/pranjal2410719/cloudflare-warp-gui?style=for-the-badge&color=e3b341)](https://github.com/pranjal2410719/cloudflare-warp-gui/stargazers)

<br/>

[Architecture](docs/ARCHITECTURE.md) •
[Contributing](CONTRIBUTING.md) •
[Code of Conduct](CODE_OF_CONDUCT.md) •
[Security](SECURITY.md) •
[Changelog](CHANGELOG.md) •
[Releases](https://github.com/pranjal2410719/cloudflare-warp-gui/releases)

<br/>

| 🔒 Connected Mode | ⚡ Disconnected Mode | 📊 Telemetry & Settings |
|:---:|:---:|:---:|
| <img src="assets/screenshots/warp-connected.png" width="270" alt="Cloudflare WARP GUI - Connected Mode" /> | <img src="assets/screenshots/warp-disconnected.png" width="270" alt="Cloudflare WARP GUI - Disconnected Mode" /> | <img src="assets/screenshots/warp-telemetry.png" width="270" alt="Cloudflare WARP GUI - Settings and Telemetry" /> |

<br/>

*Zero clutter on the main screen. Fluid dynamic brand theme transitions. Full edge telemetry in one click.*

</div>

---

## 🌟 Key Features

- **🎨 Dynamic Scoped Brand Theming**: 
  When you connect, the hero canvas smoothly transitions into Cloudflare’s signature vibrant orange (`#F6821F`) with high-contrast typography, while the top navbar and settings dialog strictly adhere to your native desktop theme (Dark or Light). Disconnecting gracefully reverts the interface to system standard tokens.

- **⚡ Hyperiux-Style Arrow-Fill Toggle**: 
  A custom Cairo-rendered vector pill button featuring an interactive circular arrow badge. Hovering or dragging expands an ink-flood fill across the button, dynamically inverting text and smoothly shifting the directional arrow. Includes an integrated 270° rotating arc spinner during tunnel handshake.

- **🎯 Zero-Clutter Main Interface**: 
  No distracting cards, nested buttons, or visual noise on the primary view. The status and toggle button take center stage.

- **📊 Real-Time Edge Telemetry**: 
  Access real-time network intelligence via the modal settings sheet:
  - **Round-Trip Ping**: Instant latency measurements with packet loss tracking.
  - **Edge Datacenter**: Identifies connected Cloudflare PoP (e.g., DEL, BOM, SIN, LHR, FRA, SJC).
  - **Live Traffic**: Real-time ingress and egress bandwidth counters.
  - **Protocol Details**: Displays MASQUE (HTTP/2 tunnel encapsulation) and Post-Quantum Kyber768 cryptography.

- **🔄 Tunnel Utilities & Diagnostics**: 
  One-click connection reset, keypair cryptographic rotation (`warp-cli tunnel rotate-keys`), and browser trace verification.

- **🛡️ Protocol Mode Switching**: 
  Seamlessly switch between Full VPN Tunnel (`WARP`), DNS over HTTPS (`DoH`), Hybrid (`WARP+DoH`), or Local SOCKS5 Proxy (`Port 40000`).

- **ℹ️ Official System About Dialog**: 
  Native `Adw.AboutWindow` accessible from navbar and Settings dialog asserting version, author provenance, licenses, and legal notices.

---

## 🥊 Feature Comparison

| Feature | Official Tray (`warp-taskbar`) | Official CLI (`warp-cli`) | **Cloudflare WARP GUI** |
|:---|:---:|:---:|:---:|
| **Interactive Desktop Window** | ❌ (Tray icon only) | ❌ (Terminal only) | **✅ Full GTK4 / Libadwaita** |
| **One-Click Connect / Disconnect** | ⚠️ (Context menu) | ❌ (CLI command) | **✅ Fluid Animated Toggle** |
| **Dynamic Brand Theme Transition** | ❌ | ❌ | **✅ Seamless Orange Transition** |
| **Real-Time Latency & Datacenter PoP** | ❌ | ⚠️ (JSON command) | **✅ Live Preferences Sheet** |
| **Zero-Clutter Interface** | ❌ | ❌ | **✅ Clean Hero Design** |
| **Native `.deb` Package Available** | ❌ | ⚠️ (Base daemon only) | **✅ Ready to Install** |
| **Freedesktop & XDG Compliant** | ⚠️ | ❌ | **✅ Validated `.desktop` & Icons** |

---

## 🚀 Installation Methods

### Method 1: Install Pre-Built Debian Package (`.deb`)

Download the latest `.deb` package from the [Releases page](https://github.com/pranjal2410719/cloudflare-warp-gui/releases/latest) and install via `apt`:

```bash
# Download latest release
wget https://github.com/pranjal2410719/cloudflare-warp-gui/releases/download/v1.0.1/cloudflare-warp-gui_1.0.1_all.deb

# Install package
sudo apt install ./cloudflare-warp-gui_1.0.1_all.deb
```

### Method 2: Universal Linux Installer (No root required)

Clone this repository and run the automated universal installer:

```bash
git clone https://github.com/pranjal2410719/cloudflare-warp-gui.git
cd cloudflare-warp-gui
./install.sh
```

This installs the binary to `~/.local/bin/warp-gui`, copies scalable SVG icons to user icon directories, and registers the desktop launcher so **Cloudflare WARP** appears directly in your application menu.

### Method 3: Running from Source / Makefile

```bash
# Test run locally
make run

# Build Debian package
make deb

# System-wide installation
sudo make install
```

---

## 🛠️ Requirements & System Dependencies

Make sure the official `cloudflare-warp` daemon is installed and registered on your system:

```bash
# Verify official warp-cli is installed
warp-cli --version

# If not registered yet, run initial setup
warp-cli registration new
```

System dependencies (Ubuntu / Debian / Pop!_OS / Linux Mint):

```bash
sudo apt update
sudo apt install -y python3 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 python3-cairo desktop-file-utils
```

For the companion web component showcase:
```bash
npm install
npm run build
```

---

## 🏗️ Architecture & Engineering

```
cloudflare-warp-gui/
├── assets/
│   ├── icons/            # Scalable SVG brand assets
│   └── screenshots/      # High-resolution UI captures
├── bin/
│   └── warp-gui          # Clean environment launcher wrapper
├── src/
│   ├── warp_gui.py       # GTK4 + Libadwaita core application
│   └── globals.css       # Tailwind stylesheet
├── components/ui/        # TypeScript & shadcn web component primitives
├── docs/
│   └── ARCHITECTURE.md   # Deep dive: Cairo renderer, IPC & FSM
├── .github/
│   ├── workflows/ci.yml  # Multi-job CI pipeline
│   ├── ISSUE_TEMPLATE/   # Issue forms (bugs, features)
│   └── PULL_REQUEST_TEMPLATE.md
├── cloudflare-warp-gui.desktop  # Freedesktop XDG desktop integration
├── build-deb.sh          # Automated Debian package builder
├── install.sh            # Universal Linux installer script
├── uninstall.sh          # Clean uninstaller script
├── Makefile              # Build automation targets
├── AUTHORS               # Authorship and copyright holders
├── NOTICE                # Intellectual property and provenance notice
├── LICENSE               # MIT License
└── CHANGELOG.md          # Version history & releases
```

For an in-depth explanation of the Cairo vector rendering pipeline, Libadwaita desktop theme isolation, asynchronous IPC thread model, and finite state machine, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## 💻 Keyboard Shortcuts

| Shortcut | Action |
|:---|:---|
| <kbd>Space</kbd> / <kbd>Enter</kbd> | Toggle Connect / Disconnect |
| <kbd>Ctrl</kbd> + <kbd>R</kbd> | Refresh Tunnel Telemetry & Status |
| <kbd>Esc</kbd> | Dismiss Preferences & About Sheets |

---

## 🛡️ Intellectual Property, Provenance & Theft-Proofing

- **Author & Maintainer**: **Pranjal Yadav** (<2k24.cs1l.2410719@gmail.com>)
- **Canonical Repository**: [https://github.com/pranjal2410719/cloudflare-warp-gui](https://github.com/pranjal2410719/cloudflare-warp-gui)
- **Copyright**: © 2026 Pranjal Yadav. All rights reserved.
- **License**: Distributed under the [MIT License](LICENSE).
- **Trademarks & Attribution**: See [NOTICE](NOTICE) and [AUTHORS](AUTHORS).

---

## 🤝 Contributing

Contributions, feature requests, and bug reports are welcome!  
Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before opening a pull request.

---

<div align="center">

**Enjoying Cloudflare WARP GUI? Give it a ⭐️ on GitHub to help others discover it!**

[![Star History Chart](https://api.star-history.com/svg?repos=pranjal2410719/cloudflare-warp-gui&type=Date)](https://star-history.com/#pranjal2410719/cloudflare-warp-gui&Date)

</div>
