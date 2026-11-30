## Description
<!-- Briefly describe the changes introduced by this pull request. -->

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] UI/UX refinement (visual styling or Cairo rendering update)
- [ ] Documentation update
- [ ] CI/CD or packaging update

## Testing Done
<!-- Detail the tests and verification steps you ran on a Linux environment. -->
- [ ] Tested on Linux desktop session (X11 / Wayland)
- [ ] Validated with `desktop-file-validate cloudflare-warp-gui.desktop`
- [ ] Verified Python compilation with `python3 -m py_compile src/warp_gui.py`
- [ ] Verified TypeScript types with `npx tsc --noEmit`
- [ ] Verified Debian package build with `./build-deb.sh`

## Checklist
- [ ] My code adheres to the coding style and guidelines in `CONTRIBUTING.md`
- [ ] I have updated relevant documentation (`README.md`, `ARCHITECTURE.md`, `CHANGELOG.md`)
- [ ] My changes generate no new warnings or regressions
- [ ] I agree to license my contribution under the project's MIT License
