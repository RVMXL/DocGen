# DocGen 0.6.2 — Audit waves 2–3 and PDF typography

[Русский](https://github.com/RVMXL/DocGen/blob/main/docs/RELEASE-0.6.2.ru.md) | English

### Added

- **PDF typography (ENG-3…6, audit wave 2)** — justification: the last line
  of a paragraph is no longer stretched; CJK documents (zh/ja/ko) are typeset with per-character
  wrapping under kinsoku rules and inter-character justification; parts of the signature on
  overflow wrap onto a new line without overlap; page numbering of
  multi-page PDFs — per the country's standard (the GOST family: 10 countries — in the middle
  of the top margin from the second page, the others — the bottom margin).
- **i18n completeness** — template descriptions in the document's language (descDoc) for 580
  templates in 25 languages; the names of all 38 countries (nameI18n) and the 38 catalog
  categories (titleI18n) in 26 interface languages; the descDoc gate added
  to check-data; the census — tools/census-i18n.ts.
- **Employment certificate for Italy** — it-work-certificato (certificato di
  lavoro, Article 2124 of the Italian Civil Code, web-verified); the
  "core × 38 countries" matrix now has no gaps. 1295 templates.
- **Process** — issue and PR templates, a release checklist (docs/release-checklist.md),
  CODEOWNERS, Dependabot (npm + GitHub Actions, weekly), a separate
  `tsc --noEmit` step in CI.
- **Process (wave 3)** — `concurrency` with cancel-in-progress in ci.yml;
  CI/Release badges in the README; the PDF samples check `tools/emit-pdf-samples.ts`
  is now in the repository (under a tsc gate).

### Fixed

- **ENG-14 (P2, wave 3)** — form data was lost when returning from the preview:
  the screen stack recreated the form empty. The input lives in the stack (initialData),
  the "Back" return shows the filled fields.
- **UX (wave 3)** — focus on the first unfilled field when validation fails;
  Enter in single-line fields generates the document (in a textarea — a line break);
  catalog: the scroll position is restored when returning from a group, the search is
  `type="search"` (native clearing), the country name is localized; onboarding: countries
  are searched by the interface language and by nameI18n (26 locales), and not only ru/en;
  in the WebView (Capacitor) the dead "Print" button is hidden (window.print does not work).
- **Legal (wave 3)** — the disclaimer "informational and reference in nature, not
  legal advice" added to the footerNote of all 28 interface locales;
  release-checklist referenced a script outside git — the path fixed.
- **ENG-25 (P1, found in wave 2)** — pdf-lib/fontkit runtime subsetting broke
  CJK font rendering: all Chinese/Japanese/Korean PDFs since v0.6.0 printed
  with blank glyphs (the structural tests did not catch the defect). The subsets
  DocGenZh/Ja/Ko are now embedded in full; PDF ≈ 1–1.5 MB instead of 30 KB,
  the text is complete (pdftoppm/pdftotext empirics + an anti-regression test).
- **Annex A: 14 legal bases** — CRA 2015 s. 20/49 (United Kingdom,
  goods/services), Korkolaki 633/1982 (Finland), ν. 4387/2016 (EFKA, Greece),
  Décret Paysage 07.11.2013 (Belgium), CT art. 345.º and Lei 7/2009 art. 33.º–47.º
  (Portugal), tvisteloven kap. 3 (Norway), 行政不服審査法 平成26年法律第68号
  (Japan), 소비자기본법 제16조 (Korea), India Post Office Act 2023 (India),
  Article 44 of Federal Law No. 273-FZ, Article 10 and Part 1 of Article 14 of Federal Law No. 255-FZ (Russia), Funktionærloven § 2a and
  Ferieloven nr. 910/2019 (Denmark), ITA s. 220(3.1) (Canada); TPL-23 (Turkey)
  checked — correct.
- **SEC** — Content-Security-Policy and a referrer policy in the markup (defense-in-depth
  for the static export; browser smoke with no errors); typescript.ignoreBuildErrors
  lifted: the build fails on type regressions, `tsc --noEmit`
  is clean (8 hidden errors fixed in src, the dead use-toast.ts and
  gen-ru.ts removed, tailwindcss-animate declared); SECURITY.md updated (0.6.x).
- **docx** — the dead "Подпись: …" fallback in the signature block removed for good
  (rightText is required by the type), the unused font-size parameter dropped.
- **LEGAL/licenses** — a LICENSE added (proprietary: using the release
  builds is allowed, the code — review/audit), THIRD-PARTY-NOTICES updated
  (react-toast/ui-toast removed, the Capacitor plugins extended), a "License" section
  in the README, `license: UNLICENSED` in package.json.
- **Capacitor 7 → 8** — core/android/cli updated to ^8 (the plugins were ^8);
  the toolchain met the v8 requirements (AGP 8.7.2, SDK 35, Java 21); sync cleaned out
  the dead capacitor-toast. The emulator smoke — wave 3 (an Android SDK is needed).

### Removed

- **Dead code (wave 3)** — tools/tmp (12 draft files), the use-mobile hook,
  isTemplateKind, templateBySlug, tailwind.config.ts, and the dependency
  tailwindcss-animate (Tailwind v4 CSS-first — the config was never read);
  the dead "Приложение:"/"________" fallbacks in the preview (label/rightText
  are required by the wave 1 gate).

### Changed

- docs/audit-fix-plan.md: Annex B → the wave 2 report, Annex C → the wave 3 report
  (14 rows in audit-fix-plan.csv: dead code, UX, hygiene, legal, the post-claims
  assessment — not expedient); audit-fix-plan.csv — 279 rows; the bumps of six
  Dependabot actions applied to main, the PRs closed.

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


**Full Changelog**: https://github.com/RVMXL/DocGen/compare/v0.6.1...v0.6.2
