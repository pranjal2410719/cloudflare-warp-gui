# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

.PHONY: all run install uninstall deb clean test check validate web-build

PREFIX ?= /usr
DESTDIR ?=

all:
	@echo "Cloudflare WARP GUI - v1.0.1 by Pranjal Yadav"
	@echo "  make run        : Run native Linux GUI client"
	@echo "  make test       : Run comprehensive test & validation suite"
	@echo "  make check      : Alias for make test"
	@echo "  make deb        : Build standalone Debian (.deb) package"
	@echo "  make web-build  : Compile React & Tailwind showcase assets"
	@echo "  make install    : Install client locally or system-wide"
	@echo "  make uninstall  : Remove client and launcher shortcuts"
	@echo "  make clean      : Clean build and cache artifacts"

run:
	python3 src/warp_gui.py

test:
	@echo "==> Validating Python compilation..."
	python3 -m py_compile src/warp_gui.py
	@echo "==> Validating Desktop Entry spec..."
	desktop-file-validate cloudflare-warp-gui.desktop
	@echo "==> Validating TypeScript types..."
	npx tsc --noEmit
	@echo "==> Validating GTK 4 & Libadwaita window initialization under Xvfb..."
	xvfb-run -a python3 -c "import gi; gi.require_version('Gtk', '4.0'); gi.require_version('Adw', '1'); from gi.repository import Adw, GLib; Adw.init(); import sys; sys.path.insert(0, 'src'); import warp_gui; app = warp_gui.WarpGuiApp(); GLib.idle_add(lambda: (warp_gui.WarpWindow(application=app).present(), app.quit())); app.run([])"
	@echo "✓ All tests and specification checks passed!"

check: test

validate:
	desktop-file-validate cloudflare-warp-gui.desktop

web-build:
	npm run build

install:
	./install.sh

uninstall:
	./uninstall.sh

deb:
	./build-deb.sh

clean:
	rm -rf dist dist-web build-deb-root src/__pycache__

