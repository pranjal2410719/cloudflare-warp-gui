#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
# ==============================================================================
# Build script for Cloudflare WARP GUI Debian Package (.deb)
# ==============================================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="1.0.1"
PACKAGE_NAME="cloudflare-warp-gui"
ARCH="all"
DIST_DIR="${SCRIPT_DIR}/dist"
BUILD_DIR="${SCRIPT_DIR}/build-deb-root"
OUTPUT_DEB="${DIST_DIR}/${PACKAGE_NAME}_${VERSION}_${ARCH}.deb"

echo "==> Building ${PACKAGE_NAME} v${VERSION} Debian package..."

# Clean previous build
rm -rf "${BUILD_DIR}"
mkdir -p "${DIST_DIR}"
mkdir -p "${BUILD_DIR}/DEBIAN"
mkdir -p "${BUILD_DIR}/usr/bin"
mkdir -p "${BUILD_DIR}/usr/share/warp-gui/src"
mkdir -p "${BUILD_DIR}/usr/share/warp-gui/assets/icons"
mkdir -p "${BUILD_DIR}/usr/share/applications"
mkdir -p "${BUILD_DIR}/usr/share/icons/hicolor/scalable/apps"

# 1. Create DEBIAN/control
cat << EOF > "${BUILD_DIR}/DEBIAN/control"
Package: ${PACKAGE_NAME}
Version: ${VERSION}
Section: net
Priority: optional
Architecture: ${ARCH}
Depends: python3 (>= 3.10), python3-gi, gir1.2-gtk-4.0, gir1.2-adw-1, python3-cairo
Recommends: cloudflare-warp
Maintainer: Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
Homepage: https://github.com/pranjal2410719/cloudflare-warp-gui
Description: Modern, minimalist Linux GUI client for Cloudflare WARP
 A native GTK4 and Libadwaita desktop utility for Cloudflare WARP VPN
 featuring a Hyperiux-style Arrow-Fill interactive toggle button, dynamic
 Cloudflare orange branding theme, zero-clutter main view, and an Adwaita
 modal preferences dialog with real-time telemetry and diagnostics.
EOF

# 2. Create postinst / postrm scripts
cat << 'EOF' > "${BUILD_DIR}/DEBIAN/postinst"
#!/usr/bin/env bash
set -e
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications 2>/dev/null || true
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t /usr/share/icons/hicolor 2>/dev/null || true
fi
exit 0
EOF
chmod 755 "${BUILD_DIR}/DEBIAN/postinst"

cat << 'EOF' > "${BUILD_DIR}/DEBIAN/postrm"
#!/usr/bin/env bash
set -e
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications 2>/dev/null || true
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t /usr/share/icons/hicolor 2>/dev/null || true
fi
exit 0
EOF
chmod 755 "${BUILD_DIR}/DEBIAN/postrm"

# 3. Copy Application Code & Assets
cp "${SCRIPT_DIR}/src/warp_gui.py" "${BUILD_DIR}/usr/share/warp-gui/src/"
chmod 755 "${BUILD_DIR}/usr/share/warp-gui/src/warp_gui.py"

if [ -d "${SCRIPT_DIR}/assets/icons" ]; then
    cp -r "${SCRIPT_DIR}/assets/icons/"* "${BUILD_DIR}/usr/share/warp-gui/assets/icons/"
    cp -r "${SCRIPT_DIR}/assets/icons/"* "${BUILD_DIR}/usr/share/icons/hicolor/scalable/apps/"
fi

# 4. Copy Desktop Entry
cp "${SCRIPT_DIR}/cloudflare-warp-gui.desktop" "${BUILD_DIR}/usr/share/applications/"
chmod 644 "${BUILD_DIR}/usr/share/applications/cloudflare-warp-gui.desktop"

# 4b. Copy Copyright, Authorship & Legal Notices (Debian doc standard)
mkdir -p "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui"
cp "${SCRIPT_DIR}/LICENSE" "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/copyright"
cp "${SCRIPT_DIR}/AUTHORS" "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/AUTHORS"
cp "${SCRIPT_DIR}/NOTICE" "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/NOTICE"
cp "${SCRIPT_DIR}/CHANGELOG.md" "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/changelog"
cp "${SCRIPT_DIR}/README.md" "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/README.md"
chmod 644 "${BUILD_DIR}/usr/share/doc/cloudflare-warp-gui/"*

# 5. Executable Launcher in /usr/bin
cat << 'EOF' > "${BUILD_DIR}/usr/bin/warp-gui"
#!/usr/bin/env bash
exec /usr/bin/env python3 /usr/share/warp-gui/src/warp_gui.py "$@"
EOF
chmod 755 "${BUILD_DIR}/usr/bin/warp-gui"

# 6. Build the debian package
dpkg-deb --build --root-owner-group "${BUILD_DIR}" "${OUTPUT_DEB}"

# Clean temporary build directory
rm -rf "${BUILD_DIR}"

echo ""
echo "======================================================================"
echo "  ✓ Debian package built successfully!"
echo "  • Package file: ${OUTPUT_DEB}"
echo "  • Size: $(du -h "${OUTPUT_DEB}" | cut -f1)"
echo "======================================================================"
echo "To install locally:"
echo "  sudo apt install ./dist/${PACKAGE_NAME}_${VERSION}_${ARCH}.deb"
echo ""
