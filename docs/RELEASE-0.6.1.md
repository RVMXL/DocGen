# DocGen 0.6.1 — Audit wave 1: P1/P2 fixes

[Русский](https://github.com/RVMXL/DocGen/blob/main/docs/RELEASE-0.6.1.ru.md) | English

### Fixed

- **ENG-1 (P1)** — the pdf-lib font cache stored bytes rather than objects: repeated
  PDF generation for the same language no longer produces a corrupted file (the second
  document embeds the fonts anew; the "10 generations in a row" unit test + an empirical
  pdftoppm run without errors).
- **LEG-1 (P1)** — the Noto Serif SC/JP/KR subsets renamed to "DocGen
  Serif Zh/Ja/Ko" (nameID 1/3/4/6/16/17; the nameID 0/13/14 attribution preserved):
  the Reserved Font Name violation under SIL OFL 1.1 §3 eliminated. The renaming
  is baked into tools/make-cjk-fonts.py, and the gate
  tools/rename-font-names.py --check has been added to CI.
- **LEG-2/LEG-4 (P1/P2)** — license texts are distributed alongside the fonts:
  gpl-3.0.txt (FreeSerif, GPLv3 + the font exception), OFL-1.1.txt
  (Liberation, the Noto subsets) and the README-fonts.txt notice; the files
  reach all the channels (out/, web.zip, APK, installers).
- **TPL-1 (P2)** — 210 "dead" form fields (the value never made it into the document)
  closed: 192 by inserting placeholders into the body in the document's language, 18 by removing
  duplicates. The "every field → placeholder" gate has been added to tools/check-data.ts.
- **TPL-2…TPL-10 (P2)** — nine incorrect legal bases: Article 84 of Federal Law No. 323-FZ +
  Government Decree No. 736 (paid medical services), Article 9.1 of Federal Law No. 81-FZ (the unified benefit), Order
  of the Ministry of Labour No. 538n (pensions), BW 7:611a and 7:656 (the Netherlands — vacation and the
  getuigschrift), Law No. 1545-IX (Ukraine), the Labor Code of Uzbekistan ZRU-798, Legea
  258-XVI/2004 (Moldova), 20 vacation days under the LFT (Mexico, the 2023 reform);
  mojibake in fi.ts and a "?" artifact in tj.ts.
- **ENG-2 (P2)** — the sonner toast container is mounted: generation success/error
  is now visible to the user; the dead dependencies @capacitor/toast and
  @radix-ui/react-toast removed.
- **ENG-7 (P3)** — the "Приложение:" fallback removed from the generators: all 81
  attachment blocks have an explicit localized label ("附件：", "Anexo:", "Қосымша:",
  "Ilova:", "Тиркеме:", "Замима:", "Приложение:"), the label field made
  required in the DocBlock type; the dead "Подпись:" fallback removed
  (rightText is required).

### Changed

- docs/audit-fix-plan.md + docs/audit-fix-plan.csv — the audit fix plan
  (wave 1 closed; web verification of TPL-16…35: 13 edits confirmed,
  5 — audit errors, including Vuosilomalaki 162/2005, 支付令 221–222, Government Decree No. 1720).

---

Self-contained builds for all platforms: the internet and a server are NOT needed,
documents are generated right on the device.

**Windows / Linux / macOS** — desktop apps (Electron).
**Android** — the app (APK), fully offline.
**Web** — a static site: unpack and deploy on any hosting
(nginx, Apache, GitHub Pages — see the README → "Deploying the web version").

SHA-256 checksums — in the `SHA256SUMS.txt` file in the release.
Android is signed with a stable key: the certificate SHA-256 is in the README ("Android" section).

The macOS build is added to the release by a separate job a bit later —
GitHub mac runners are often queued.

There is no iOS build: publishing requires an Apple Developer Program account and Apple signing (see the README → "Download").


**Full Changelog**: https://github.com/RVMXL/DocGen/compare/v0.6.0...v0.6.1
