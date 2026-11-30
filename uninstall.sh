#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
# ==============================================================================
# Cloudflare WARP GUI - Uninstaller
# ==============================================================================

set -e

APP_NAME="Cloudflare WARP GUI"
DESKTOP_FILE="cloudflare-warp-gui.desktop"

if [ "$EUID" -eq 0 ]; then
    INSTALL_PREFIX="/usr"
    BIN_DIR="/usr/bin"
    APP_DIR="/usr/share/warp-gui"
    DOC_DIR="/usr/share/doc/cloudflare-warp-gui"
    DESKTOP_DIR="/usr/share/applications"
    ICON_DIR="/usr/share/icons/hicolor/scalable/apps"
else
    INSTALL_PREFIX="${HOME}/.local"
    BIN_DIR="${HOME}/.local/bin"
    APP_DIR="${HOME}/.local/share/warp-gui"
    DOC_DIR="${HOME}/.local/share/doc/cloudflare-warp-gui"
    DESKTOP_DIR="${HOME}/.local/share/applications"
    ICON_DIR="${HOME}/.local/share/icons/hicolor/scalable/apps"
fi

echo "==> Uninstalling ${APP_NAME} from ${INSTALL_PREFIX}..."

rm -f "${BIN_DIR}/warp-gui"
rm -rf "${APP_DIR}"
rm -rf "${DOC_DIR}"
rm -f "${DESKTOP_DIR}/${DESKTOP_FILE}"

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "${DESKTOP_DIR}" 2>/dev/null || true
fi

echo "✓ ${APP_NAME} uninstalled successfully."
