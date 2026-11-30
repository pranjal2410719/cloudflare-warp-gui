# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.1] - 2026-12-01

### Added
- **Authorship & Intellectual Property Assertions**:
  - Embedded `Adw.AboutWindow` accessible from navbar and Settings dialog asserting Pranjal Yadav as author, GitHub repository link, and license.
  - Added formal `AUTHORS`, `NOTICE`, and `LICENSE` (MIT) files.
  - Added SPDX license identifiers and copyright headers across Python, TypeScript, Bash, and Make source files.
- **Project Documentation & Architecture**:
  - Comprehensive `docs/ARCHITECTURE.md` detailing the Cairo vector renderer, Libadwaita desktop theme binding, asynchronous IPC thread model, and finite state machine.
  - Added `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md`.
- **CI/CD Automation & GitHub Governance**:
  - Multi-job GitHub Actions workflow (`.github/workflows/ci.yml`) validating Python compilation, TypeScript types, Freedesktop desktop entry compliance, and Debian package build.
  - Standardized GitHub issue templates (`bug_report.yml`, `feature_request.yml`, `config.yml`) and pull request template (`PULL_REQUEST_TEMPLATE.md`).
- **Desktop Specification Compliance**:
  - Updated `cloudflare-warp-gui.desktop` Categories to `Network;RemoteAccess;GTK;` for full freedesktop.org validation compliance.

### Changed
- Elevated application version to `1.0.1`.
- Cleaned root workspace by removing duplicate `demo.tsx` in favor of `components/ui/demo.tsx`.
- Updated Debian package maintainer metadata to `Pranjal Yadav <2k24.cs1l.2410719@gmail.com>`.

---

## [1.0.0] - 2026-12-01

### Added
- Initial release of Cloudflare WARP Linux GUI.
- Native GTK 4 and Libadwaita desktop interface for Ubuntu, Debian, Pop!_OS, and GNOME desktops.
- Custom Cairo vector-rendered `ArrowFillToggleButton` with ink-wipe effect, gliding directional arrow, and animated spinner.
- Scoped dynamic brand theming: hero body transitions smoothly to Cloudflare Orange (`#F6821F`) on connect while keeping navbar and dialogs bound to system theme.
- Modal preferences dialog displaying real-time edge telemetry (round-trip ping, edge PoP, bandwidth counters, MASQUE, and Post-Quantum encryption).
- Protocol mode switching (`WARP`, `DoH`, `WARP+DoH`, `Proxy`).
- Tunnel diagnostic actions (connection reset, cryptographic keypair rotation).
- Automated Debian package builder (`build-deb.sh`) and universal installer (`install.sh`).
- React / Tailwind / TypeScript showcase components under `components/ui/`.
