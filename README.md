# Cloudflare WARP Linux GUI

A modern, responsive desktop GUI utility for Cloudflare WARP on Linux, built with GTK 4 and Libadwaita.

---

## Highlights

- **Kokonut-Style Slide Toggle**: Bidirectional slide-to-confirm mechanism. Slide right to connect; thumb latches right while connected; slide left to disconnect.
- **Dynamic Brand Theme**: Full window transitions to signature Cloudflare Orange (`#F6821F`) when connected, and gracefully reverts to native system theme when disconnected.
- **Zero-Clutter Main Interface**: Clean hero view with connection status and toggle control.
- **Preferences Dialog**: Access latency metrics, edge datacenter location, protocol mode selection, key rotation, and device info via the navbar settings button.
- **Strict State Synchronization**: Automatic background synchronization with `warp-cli`.

---

## Installation

### Option 1: Install Debian Package (.deb)

Download the latest `.deb` release:

```bash
sudo apt install ./dist/cloudflare-warp-gui_1.0.0_all.deb
```

### Option 2: Run Installer Script

From this repository:

```bash
# System-wide installation
sudo ./install.sh

# Or local user installation
./install.sh
```

---

## Building from Source

### Dependencies

- Python >= 3.10
- `python3-gi`
- `gir1.2-gtk-4.0`
- `gir1.2-adw-1`
- `python3-cairo`
- `cloudflare-warp` (official client)

Install dependencies on Ubuntu / Debian:

```bash
sudo apt update
sudo apt install -y python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 python3-cairo
```

### Build .deb Package

```bash
./build-deb.sh
```

Package will be generated in `dist/cloudflare-warp-gui_1.0.0_all.deb`.

---

## Usage

Launch from your application menu or run from terminal:

```bash
warp-gui
```

---

## Uninstallation

```bash
sudo ./uninstall.sh
# or if installed as user:
./uninstall.sh
```

---

## License

MIT License.
