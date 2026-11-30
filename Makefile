# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

.PHONY: all run install uninstall deb clean

PREFIX ?= /usr
DESTDIR ?=

all:
	@echo "Cloudflare WARP GUI"
	@echo "Run 'make run' to test"
	@echo "Run 'sudo make install' to install system-wide"
	@echo "Run 'make deb' to build .deb package"

run:
	python3 src/warp_gui.py

install:
	./install.sh

uninstall:
	./uninstall.sh

deb:
	./build-deb.sh

clean:
	rm -rf dist build-deb-root
