#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
# ==============================================================================
# Cloudflare WARP GUI - Universal Linux Installer
# Installs application files, icons, desktop launcher, and PATH binary.
# ==============================================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_NAME="Cloudflare WARP GUI"
DESKTOP_FILE="cloudflare-warp-gui.desktop"

# Check root vs user installation
if [ "$EUID" -eq 0 ]; then
    INSTALL_PREFIX="/usr"
    BIN_DIR="/usr/bin"
    APP_DIR="/usr/share/warp-gui"
    DOC_DIR="/usr/share/doc/cloudflare-warp-gui"
    DESKTOP_DIR="/usr/share/applications"
    ICON_DIR="/usr/share/icons/hicolor/scalable/apps"
    echo "==> Running system-wide installation to ${INSTALL_PREFIX}..."
else
    INSTALL_PREFIX="${HOME}/.local"
    BIN_DIR="${HOME}/.local/bin"
    APP_DIR="${HOME}/.local/share/warp-gui"
    DOC_DIR="${HOME}/.local/share/doc/cloudflare-warp-gui"
    DESKTOP_DIR="${HOME}/.local/share/applications"
    ICON_DIR="${HOME}/.local/share/icons/hicolor/scalable/apps"
    echo "==> Running user-level installation to ${INSTALL_PREFIX}..."
fi

echo "==> Installing ${APP_NAME}..."

# Create target directories
mkdir -p "${BIN_DIR}"
mkdir -p "${APP_DIR}/src"
mkdir -p "${APP_DIR}/assets/icons"
mkdir -p "${DOC_DIR}"
mkdir -p "${DESKTOP_DIR}"
mkdir -p "${ICON_DIR}"

# 1. Copy application files
cp "${SCRIPT_DIR}/src/warp_gui.py" "${APP_DIR}/src/"
chmod 755 "${APP_DIR}/src/warp_gui.py"

if [ -d "${SCRIPT_DIR}/assets/icons" ]; then
    cp -r "${SCRIPT_DIR}/assets/icons/"* "${APP_DIR}/assets/icons/"
    # Copy icons to system / user icon theme directory for launcher recognition
    cp -r "${SCRIPT_DIR}/assets/icons/"* "${ICON_DIR}/"
fi

# 2. Install executable launcher
cat << 'EOF' > "${BIN_DIR}/warp-gui"
#!/usr/bin/env bash
if [ -f "/usr/share/warp-gui/src/warp_gui.py" ]; then
    exec /usr/bin/env python3 /usr/share/warp-gui/src/warp_gui.py "$@"
elif [ -f "$HOME/.local/share/warp-gui/src/warp_gui.py" ]; then
    exec /usr/bin/env python3 "$HOME/.local/share/warp-gui/src/warp_gui.py" "$@"
else
    exec /usr/bin/env python3 /usr/share/warp-gui/warp_gui.py "$@"
fi
EOF
chmod 755 "${BIN_DIR}/warp-gui"

# 3. Install desktop launcher
cp "${SCRIPT_DIR}/${DESKTOP_FILE}" "${DESKTOP_DIR}/"
chmod 644 "${DESKTOP_DIR}/${DESKTOP_FILE}"

# 3b. Install documentation & provenance footprint
cp "${SCRIPT_DIR}/LICENSE" "${DOC_DIR}/copyright"
cp "${SCRIPT_DIR}/AUTHORS" "${DOC_DIR}/AUTHORS"
cp "${SCRIPT_DIR}/NOTICE" "${DOC_DIR}/NOTICE"
cp "${SCRIPT_DIR}/CHANGELOG.md" "${DOC_DIR}/changelog"
cp "${SCRIPT_DIR}/README.md" "${DOC_DIR}/README.md"
chmod 644 "${DOC_DIR}/"*

# 4. Update system caches if tools are present
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "${DESKTOP_DIR}" 2>/dev/null || true
fi

if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t "$(dirname "${ICON_DIR}")" 2>/dev/null || true
fi

echo ""
echo "======================================================================"
echo "  ✓ ${APP_NAME} installed successfully!"
echo "  • Executable:      ${BIN_DIR}/warp-gui"
echo "  • Application Dir: ${APP_DIR}"
echo "  • Desktop Entry:   ${DESKTOP_DIR}/${DESKTOP_FILE}"
echo "  • Documentation:   ${DOC_DIR}"
echo "======================================================================"
echo "You can now launch 'Cloudflare WARP' from your Application Menu"
echo "or run 'warp-gui' directly in your terminal."
echo ""
