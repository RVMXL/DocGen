# DocGen 0.3.0 — Builds for all platforms

[Русский](https://github.com/RVMXL/DocGen/blob/main/docs/RELEASE-0.3.0.ru.md) | English

Self-contained builds for all platforms: the internet and a server are NOT needed,
documents are generated right on the device.

**Windows / Linux / macOS** — desktop apps (Electron).
**Android** — the app (APK), fully offline.
**Web** — a static site: unpack and deploy on any hosting
(nginx, Apache, GitHub Pages — see the README → "Deploying the web version").

SHA-256 checksums — in the `SHA256SUMS.txt` file in the release.
Android is signed with a stable key: the certificate SHA-256 is in the README ("Android" section).

The macOS build may be added to the release by a separate job a bit later —
GitHub mac runners for private repositories are often queued.

There is no iOS build: publishing requires an Apple Developer Program account and Apple signing (see the README → "Download").


**Full Changelog**: https://github.com/RVMXL/DocGen/compare/v0.2.0...v0.3.0
