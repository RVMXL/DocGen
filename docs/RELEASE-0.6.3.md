# DocGen 0.6.3 — Desktop save fix, new app icon, English social preview

[Русский](https://github.com/RVMXL/DocGen/blob/main/docs/RELEASE-0.6.3.ru.md) | English

### Fixed

- **Desktop (Electron): generated documents were never saved (Windows / Linux / macOS)** —
  in Electron 44+ calling `event.preventDefault()` in the session
  `will-download` handler cancels the download immediately
  (`session.cc: item->Cancel(true) + item->Remove()`). The previous handler
  pattern — preventDefault, then an async save dialog, then
  `item.setSavePath()` on the already-dead item — silently dropped the file
  while the renderer still showed a success toast. The dialog is now shown
  synchronously (`dialog.showSaveDialogSync`) inside the callback and the
  path is set before the handler returns; `preventDefault` is used only when
  the user cancels. Verified on a headless Electron 44 harness (blob over the
  custom `app://` protocol); an anti-regression check added to
  tests/structure.test.ts.

### Changed

- **New app icon** — replaces the default Capacitor icon in the same palette
  (dark graphite + white): a document sheet with a folded corner. Regenerated
  for all densities (Android `mipmap-*`: launcher / round / adaptive
  foreground, adaptive background #FFFFFF → #2D2D2D), desktop
  `icon.png`/`icon.ico` (16–256), favicon `public/logo.png`, and the
  `@capacitor/assets` master (`mobile-assets/icon-only.png`). Reproducible:
  `python3 tools/make-icons.py`.
- **English social preview** — `.github/social-preview.png` regenerated in
  English (the repository's primary language): the same document glyph, the
  tagline, and real catalog figures (38 countries, 1295 templates).
  Reproducible: `python3 tools/make-social-preview.py`.
- **Links** — au-gov-accc portal URL updated after the ACCC site
  restructuring (`about-us/contact-us-or-report-an-issue`, web-verified);
  the check-links CI gate is green again.

---

Self-contained builds for all platforms: the internet and a server are NOT needed,
documents are generated right on the device.

**Windows / Linux / macOS** — desktop apps (Electron).
**Android** — the app (APK), fully offline.
**Web** — a static site: unpack and deploy on any hosting
(nginx, Apache, GitHub Pages — see the README → "Deploying the web version").

SHA-256 checksums — in the `SHA256SUMS.txt` file in the release.
Android is signed with a stable key: the certificate SHA-256 is in the README ("Android" section).


**Full Changelog**: https://github.com/RVMXL/DocGen/compare/v0.6.2...v0.6.3
