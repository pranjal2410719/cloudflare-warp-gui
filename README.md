<div align="center">

# ⚡ Cloudflare WARP Linux GUI

**A modern, responsive, and minimalist desktop client for Cloudflare WARP on Linux.**  
Built natively with **GTK 4**, **Libadwaita**, and **Cairo**.

[![Release](https://img.shields.io/github/v/release/pranjal2410719/cloudflare-warp-gui?style=for-the-badge&color=F6821F)](https://github.com/pranjal2410719/cloudflare-warp-gui/releases)
[![License](https://img.shields.io/github/license/pranjal2410719/cloudflare-warp-gui?style=for-the-badge&color=24292e)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20(Ubuntu%20%7C%20Debian%20%7C%20Arch%20%7C%20Fedora)-blue?style=for-the-badge&logo=linux)](https://github.com/pranjal2410719/cloudflare-warp-gui)
[![GTK4](https://img.shields.io/badge/UI-GTK4%20%2B%20Libadwaita-4a90d9?style=for-the-badge&logo=gnome)](https://gnome.pages.gitlab.gnome.org/libadwaita/)
[![Stars](https://img.shields.io/github/stars/pranjal2410719/cloudflare-warp-gui?style=for-the-badge&color=e3b341)](https://github.com/pranjal2410719/cloudflare-warp-gui/stargazers)

<br/>

| 🔒 Connected Mode | ⚡ Disconnected Mode | 📊 Telemetry & Modes |
|:---:|:---:|:---:|
| <img src="assets/screenshots/warp-connected.png" width="270" alt="Cloudflare WARP GUI - Connected Mode" /> | <img src="assets/screenshots/warp-disconnected.png" width="270" alt="Cloudflare WARP GUI - Disconnected Mode" /> | <img src="assets/screenshots/warp-telemetry.png" width="270" alt="Cloudflare WARP GUI - Settings and Telemetry" /> |

<br/>

*Zero clutter on the main screen. Smooth dynamic theme transitions. Full edge telemetry in one click.*

</div>

---

## 🌟 Key Features

- **🎨 Dynamic Brand Theming**: 
  When you connect, the entire window smoothly transitions into Cloudflare’s signature vibrant orange (`#F6821F`) with seamless titlebar integration. Disconnecting gracefully reverts the interface to your native system dark or light theme.

- **⚡ Hyperiux-Style Arrow-Fill Toggle**: 
  A custom Cairo-rendered pill button featuring an interactive circular arrow badge. Hovering or clicking expands an ink-flood fill across the button, inverting text and smoothly shifting the directional arrow. Includes an integrated spinner during tunnel handshake.

- **🎯 Zero-Clutter Main Interface**: 
  No unnecessary cards, nested buttons, or visual noise on the primary view. The status and toggle button take center stage.

- **📊 Real-Time Edge Telemetry**: 
  Access real-time network intelligence via the navbar settings dialog:
  - **Round-Trip Ping**: Instant latency measurements with packet loss tracking.
  - **Edge Datacenter**: Identifies connected Cloudflare PoP (e.g., DEL, BOM, SIN, LHR, FRA, SJC).
  - **Live Traffic**: Real-time ingress and egress bandwidth counters.
  - **Protocol Details**: Displays MASQUE (HTTP/2 tunnel encapsulation) and Post-Quantum Kyber768 cryptography.

- **🔄 Tunnel Utilities**: 
  One-click connection reset, keypair cryptographic rotation (`warp-cli tunnel rotate-keys`), and browser trace verification.

- **🛡️ Protocol Mode Switching**: 
  Easily switch between Full VPN Tunnel (`WARP`), DNS over HTTPS (`DoH`), Hybrid (`WARP+DoH`), or Local SOCKS5 Proxy (`Port 40000`).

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

---

## 🚀 Installation

### Option 1: Install Pre-Built Debian Package (`.deb`)

Download the latest `.deb` package from the [Releases page](https://github.com/pranjal2410719/cloudflare-warp-gui/releases/latest) and install via `apt`:

```bash
# Download latest release
wget https://github.com/pranjal2410719/cloudflare-warp-gui/releases/download/v1.0.0/cloudflare-warp-gui_1.0.0_all.deb

# Install package
sudo apt install ./cloudflare-warp-gui_1.0.0_all.deb
```

### Option 2: Quick User Installation (No root required)

Clone this repository and run the automated installer:

```bash
git clone https://github.com/pranjal2410719/cloudflare-warp-gui.git
cd cloudflare-warp-gui
./install.sh
```

This installs the binary to `~/.local/bin/warp-gui`, copies scalable SVG icons, and registers the desktop launcher so **Cloudflare WARP** appears directly in your application menu.

---

## 🛠️ Requirements & Dependencies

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
sudo apt install -y python3 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 python3-cairo
```

---

## 💻 Usage

Launch the GUI from your desktop environment's application launcher or run in terminal:

```bash
warp-gui
```

### Keyboard Shortcuts

| Shortcut | Action |
|:---|:---|
| <kbd>Space</kbd> / <kbd>Enter</kbd> | Toggle Connect / Disconnect |
| <kbd>Ctrl</kbd> + <kbd>R</kbd> | Refresh Tunnel Telemetry & Status |
| <kbd>Esc</kbd> | Dismiss Preferences Sheet |

---

## 🏗️ Architecture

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
├── cloudflare-warp-gui.desktop  # XDG desktop integration
├── build-deb.sh          # Automated Debian package builder
├── install.sh            # Universal Linux installer script
└── uninstall.sh          # Clean uninstaller script
```

---

## 🤝 Contributing

Contributions, feature requests, and bug reports are welcome!  
Feel free to open an [Issue](https://github.com/pranjal2410719/cloudflare-warp-gui/issues) or submit a [Pull Request](https://github.com/pranjal2410719/cloudflare-warp-gui/pulls).

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">

**Enjoying Cloudflare WARP GUI? Give it a ⭐️ on GitHub to help others discover it!**

[![Star History Chart](https://api.star-history.com/svg?repos=pranjal2410719/cloudflare-warp-gui&type=Date)](https://star-history.com/#pranjal2410719/cloudflare-warp-gui&Date)

</div>
