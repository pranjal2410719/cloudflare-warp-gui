# Contributing to Cloudflare WARP Linux GUI

Thank you for your interest in contributing to **Cloudflare WARP Linux GUI**! This document provides instructions for setting up your development workspace, submitting improvements, and adhering to project coding standards.

---

## 1. Code of Conduct

All contributors and maintainers are expected to uphold a welcoming, respectful, and harassment-free community environment. Please review [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for details.

---

## 2. Getting Started

### Prerequisites

To test and develop the native Linux GUI application:
- Python 3.10+
- PyGObject (`python3-gi`)
- GTK 4 (`gir1.2-gtk-4.0`)
- Libadwaita (`gir1.2-adw-1`)
- Cairo (`python3-cairo`)
- Cloudflare WARP CLI (`warp-cli`)

On Ubuntu / Debian systems:
```bash
sudo apt update
sudo apt install -y python3 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 python3-cairo desktop-file-utils
```

For the companion web component showcase:
- Node.js 18+ & npm
```bash
npm install
```

---

## 3. Local Development & Verification

### Running the Native Application Locally
```bash
python3 src/warp_gui.py
```
or using Make:
```bash
make run
```

### Validating Code Quality

1. **Python Syntax Verification**:
   ```bash
   python3 -m py_compile src/warp_gui.py
   ```

2. **Desktop File Compliance**:
   Ensure the desktop entry strictly passes Freedesktop validation:
   ```bash
   desktop-file-validate cloudflare-warp-gui.desktop
   ```

3. **TypeScript / Showcase Check**:
   ```bash
   npx tsc --noEmit
   ```

4. **Debian Package Build Test**:
   ```bash
   ./build-deb.sh
   ```

---

## 4. Pull Request Workflow

1. Fork the canonical repository: `https://github.com/pranjal2410719/cloudflare-warp-gui`
2. Create a dedicated feature branch:
   ```bash
   git checkout -b feature/my-enhancement
   ```
3. Commit your changes following conventional commit syntax:
   - `feat:` New user-facing feature or enhancement
   - `fix:` Bug fix
   - `docs:` Documentation improvements
   - `style:` Formatting or aesthetic adjustments
   - `refactor:` Code restructuring without functional change
   - `test:` Test additions or updates
4. Test your changes thoroughly on a native Linux desktop session (X11 or Wayland).
5. Push to your fork and submit a Pull Request targeting `main`.

---

## 5. Intellectual Property & License Notice

By contributing to this repository, you agree that your contributions will be licensed under the project's [MIT License](LICENSE), with copyright and provenance retained by the author and contributors.
