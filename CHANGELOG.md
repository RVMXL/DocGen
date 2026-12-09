# Changelog

[Русский](CHANGELOG.ru.md) | English

All notable changes to DocGen are recorded in this file; the order is reverse
chronological, and a version's date = the date of its release tag in git. The
format follows the spirit of Keep a Changelog, and versions follow semver
(`vX.Y.Z` tags).

**Release policy:** all releases are published marked **prerelease** — until
user feedback accumulates. A push of a `v*` tag triggers the release pipeline:
unit tests, smoke checks, and a build of all platforms (Windows / Linux /
macOS / Android / web) in a single release. The macOS artifact often appears
in the release later than the rest — GitHub's macOS runners are queued.

The per-version change history is duplicated in the release notes; the full
diff is available via the "Full Changelog" links on the release page.

## [0.6.3] — 2026-12-10

### Fixed

- **Desktop: generated documents were never saved (Windows and all OSes)** —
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

## [0.6.2] — 2026-10-25

### Added

- **PDF typography (ENG-3…6, audit wave 2)** — justification: the last line of
  a paragraph no longer stretches; CJK documents (zh/ja/ko) are typeset with
  per-character line breaking under kinsoku rules and inter-character
  justification; signature parts wrap to a new line on overflow without
  overlapping; multi-page PDFs get page numbering per the country's standard
  (GOST family: 10 countries — centered in the top margin from the second page
  onward, the rest — the bottom margin).
- **i18n completeness** — template descriptions in the document language
  (descDoc) for 580 templates across 25 languages; the names of all 38
  countries (nameI18n) and 38 catalog categories (titleI18n) in 26 interface
  languages; a descDoc gate added to check-data; the census —
  tools/census-i18n.ts.
- **Employment certificate for Italy** — it-work-certificato (certificato di
  lavoro, Art. 2124 of the Italian Civil Code, web-verified); the
  "core × 38 countries" matrix now has no gaps. 1295 templates.
- **Process** — issue and PR templates, a release checklist
  (docs/release-checklist.md), CODEOWNERS, Dependabot (npm + GitHub Actions,
  weekly), a separate `tsc --noEmit` step in CI.
- **Process (wave 3)** — `concurrency` with cancel-in-progress in ci.yml;
  CI/Release badges in README; the PDF sample check `tools/emit-pdf-samples.ts`
  is now in the repository (under the tsc gate).

### Fixed

- **ENG-14 (P2, wave 3)** — form data was lost when returning from the
  preview: the screen stack recreated the form empty. Input now lives in the
  stack (initialData), and "Back" shows the filled-in fields.
- **UX (wave 3)** — focus moves to the first unfilled field when validation
  fails; Enter in single-line fields generates the document (in a textarea —
  a line break); catalog: the scroll position is restored when returning from
  a group, search uses `type="search"` (native clearing), the country name is
  localized; onboarding: countries are searched by the interface language and
  by nameI18n (26 locales), not only ru/en; in the WebView (Capacitor) the
  dead "Print" button is hidden (window.print does not work).
- **Legal (wave 3)** — the disclaimer "informational and reference in nature,
  not legal advice" added to footerNote in all 28 interface locales;
  release-checklist referenced a script outside git — path fixed.
- **ENG-25 (P1, found in wave 2)** — runtime subsetting in pdf-lib/fontkit
  broke CJK font rendering: all Chinese/Japanese/Korean PDFs since v0.6.0
  printed with blank glyphs (the structural tests did not catch the defect).
  The DocGenZh/Ja/Ko subsets are now embedded in full; PDF ≈ 1–1.5 MB instead
  of 30 KB, with complete text (pdftoppm/pdftotext empirical checks + an
  anti-regression test).
- **Annex A: 14 legal bases** — CRA 2015 s. 20/49 (United Kingdom,
  goods/services), Korkolaki 633/1982 (Finland), ν. 4387/2016 (EFKA, Greece),
  Décret Paysage 07.11.2013 (Belgium), CT art. 345.º and Lei 7/2009
  art. 33.º–47.º (Portugal), tvisteloven kap. 3 (Norway), 行政不服審査法
  平成26年法律第68号 (Japan), 소비자기본법 제16조 (South Korea), India Post
  Office Act 2023 (India), Art. 44 of Federal Law No. 273-FZ, Art. 10 and
  Part 1 of Art. 14 of Federal Law No. 255-FZ (Russia), Funktionærloven § 2a
  and Ferieloven nr. 910/2019 (Denmark), ITA s. 220(3.1) (Canada); TPL-23
  (Turkey) checked — correct.
- **SEC** — Content-Security-Policy and a referrer policy in the markup
  (defense-in-depth for the static export; the browser smoke runs without
  errors); typescript.ignoreBuildErrors removed: the build fails on type
  regressions, `tsc --noEmit` is clean (8 hidden errors fixed in src, the
  dead use-toast.ts and gen-ru.ts removed, tailwindcss-animate declared);
  SECURITY.md brought up to date (0.6.x).
- **docx** — the dead "Signature: …" fallback in the signature block removed
  for good (rightText is required by the type), the unused font-size parameter
  dropped.
- **LEGAL/licenses** — LICENSE added (proprietary: use of the release builds
  is allowed, the code is for review/audit), THIRD-PARTY-NOTICES brought up
  to date (react-toast/ui-toast removed, Capacitor plugins expanded), a
  "License" section in README, `license: UNLICENSED` in package.json.
- **Capacitor 7 → 8** — core/android/cli updated to ^8 (the plugins were
  already ^8); the toolchain met the v8 requirements (AGP 8.7.2, SDK 35,
  Java 21); sync cleaned out the dead capacitor-toast. Emulator smoke —
  wave 3 (requires the Android SDK).

### Removed

- **Dead code (wave 3)** — tools/tmp (12 draft files), the use-mobile hook,
  isTemplateKind, templateBySlug, tailwind.config.ts and the
  tailwindcss-animate dependency (Tailwind v4 is CSS-first — the config was
  never read); the dead "Attachment:"/"________" fallbacks in the preview
  (label/rightText made mandatory by the wave 1 gate).

### Changed

- docs/audit-fix-plan.md: Annex B → the wave 2 report, Annex C → the wave 3
  report (14 rows in audit-fix-plan.csv: dead code, UX, hygiene, legal, the
  post-claims assessment — deemed inexpedient); audit-fix-plan.csv — 279 rows;
  the six Dependabot action bumps applied to main, PRs closed.

## [0.6.1] — 2026-10-25

### Fixed

- **ENG-1 (P1)** — the pdf-lib font cache stored bytes instead of objects:
  regenerating a PDF for the same language no longer produces a corrupted
  file (the second document embeds the fonts anew; a "10 generations in a
  row" unit test + an empirical pdftoppm run with no errors).
- **LEG-1 (P1)** — the Noto Serif SC/JP/KR subsets renamed to "DocGen Serif
  Zh/Ja/Ko" (nameID 1/3/4/6/16/17; the nameID 0/13/14 attribution preserved):
  resolves the Reserved Font Name violation under SIL OFL 1.1 §3. The
  renaming is baked into tools/make-cjk-fonts.py, and a
  tools/rename-font-names.py --check gate added to CI.
- **LEG-2/LEG-4 (P1/P2)** — the license texts are distributed alongside the
  fonts: gpl-3.0.txt (FreeSerif, GPLv3 + the font exception), OFL-1.1.txt
  (Liberation, the Noto subsets) and the README-fonts.txt notice; the files
  reach all delivery channels (out/, web.zip, APK, installers).
- **TPL-1 (P2)** — 210 "dead" form fields (the value never reached the
  document) closed: 192 by inserting placeholders into the body in the
  document language, 18 by removing duplicates. An "every field →
  placeholder" gate added to tools/check-data.ts.
- **TPL-2…TPL-10 (P2)** — nine incorrect legal bases: Art. 84 of Federal Law
  No. 323-FZ + Government Decree No. 736 (paid medical services), Art. 9.1 of
  Federal Law No. 81-FZ (the unified benefit), Ministry of Labor Order
  No. 538n (pensions), BW 7:611a and 7:656 (Netherlands — vacation and
  getuigschrift), Law No. 1545-IX (Ukraine), the Labor Code of Uzbekistan
  ZRU-798, Legea 258-XVI/2004 (Moldova), 20 vacation days under the LFT
  (Mexico, the 2023 reform); mojibake in fi.ts and a "?" artifact in tj.ts.
- **ENG-2 (P2)** — the sonner toast container is mounted: generation
  success/errors are now visible to the user; the dead @capacitor/toast and
  @radix-ui/react-toast dependencies removed.
- **ENG-7 (P3)** — the "Attachment:" fallback removed from the generators:
  all 81 attachment blocks have an explicit localized label ("附件：",
  "Anexo:", "Қосымша:", "Ilova:", "Тиркеме:", "Замима:", "Приложение:"),
  and the label field is made required in the DocBlock type; the dead
  "Signature:" fallback removed (rightText is required).

### Changed

- docs/audit-fix-plan.md + docs/audit-fix-plan.csv — the audit fix plan
  (wave 1 closed; web verification of TPL-16…35: 13 fixes confirmed, 5 —
  audit errors, including Vuosilomalaki 162/2005, 支付令 221–222, Government
  Decree No. 1720).

## [0.6.0] — 2026-10-22

### Added

- **Wave 6: 8 countries with advanced bureaucracy** — the catalog grew from
  30 to 38 countries and from 1054 to 1294 templates (30 per new country):
  **Netherlands** (Rijksoverheid/MijnOverheid; BW 7 — Burgerlijk Wetboek:
  BW 7:634 (4× the weekly vacation pay norm), BW 7:629 (wages during
  illness), WAZO, Wet flexibel werken, BW 6:82 ingebrekestelling, Wkkgz,
  WGBO, Awb 6:7 — bezwaarschrift 6 weeks, Kifid, SVB/AOW), **Belgium**
  (belgium.be; Loi du 3 juillet 1978, Code du travail, Livre VI/VII Code de
  droit économique, sommation interpellative — Code judiciaire art. 1144,
  RGPD/Loi 30 juillet 2018 (APD), Loi du 22 août 2002 (patient rights),
  Loi du 20 février 1991 (residential lease), CPAS — Loi du 12 avril 1965,
  Service fédéral des Pensions; templates in French — one of the three
  official languages), **Portugal** (gov.pt/ePortugal; Código do Trabalho —
  art. 238 (22 dias úteis), art. 366 (préaviso 30 dias), Lei 84/2012
  (licença parental), Lei 24/96 + DL 67/2003, Código Civil (constituição em
  mora, mútuo, vizinhança), CPA (DL 4/2020), CNPD, LGT — reclamação
  graciosa, DL 84/2021 (SysReclama/Banco de Portugal), NRAU (Lei 6/2006),
  DL 9/2007 (ruído)), **Sweden** (Skatteverket/Försäkringskassan;
  Semesterlagen 1977:480 (25 dagar), LAS 1982:80 (uppsägningstid 1 månad),
  Föräldraledighetslagen 1995:584, sjuklönelagen, Konsumentköplagen
  2022:260, Kronofogden — betalningsföreläggande, IMY (GDPR), JO, ARN,
  Skatteförfarandelagen 2011:1244, Patientlagen 2014:821, Patientdatalagen
  2008:355, Skollagen 2010:800), **Norway** (Altinn/NAV; ferieloven (25
  arbeidsdager), arbeidsmiljøloven § 15-3, folketrygdloven (sykepenger,
  foreldrepenger, alderspensjon), forbrukerkjøpsloven, husleieloven,
  forliksrådet, skattebetalingsloven, pasient- og brukerrettighetsloven,
  opplæringsloven, gjeldsbrevlova), **Denmark** (borger.dk/skat.dk;
  ferieloven (5 ugers), funktionærloven, barselsloven 2021, købeloven,
  lejeloven, Datatilsynet, Folketingets Ombudsmand, Ankestyrelsen
  (frist 4 uger), Skattekontrolloven, Sundhedsloven (patientklagenævn),
  Folkeskoleloven), **Finland** (Suomi.fi/Kela; vuosilomalaki 162/2005
  (24 arkipäivää), työsopimuslaki 55/2001 (irtisanomisaika), perhevapaalaki,
  kuluttajansuojalaki 38/1978, asuinhunoneiston vuokrauslaki 481/1995,
  velkakirjalaki 622/1947, tietosuojalaki, verotusmenettelylaki 1558/1995,
  sosiaaliturvan muutoksenhaku (Kela → lautakunta), potilaslaki 785/1992,
  potilastietolaki 22/2019, perusopetuslaki 628/1998, yliopistolaki
  558/2009), **Greece** (gov.gr/AADE; π.δ. 741/2016 (κανονική άδεια —
  20 εργάσιμες), ν. 3899/2010 (προειδοποίηση απόλυσης), ΑΚ (καταγγελία,
  ζημίες, μίσθωση, δάνειο, εξουσιοδότηση), ΚΠολΔ, ν. 2251/1994 (ΓΓΚ),
  ν. 4624/2019 (Αρχή Προστασίας Δεδομένων), ν. 3094/2003 (Συνήγορος του
  Πολίτη), ΚΦΔ ν. 4174/2013 (ενδικοφανής προσφυγή), ΕΦΚА ν. 4389/2016,
  ν. 4670/2020, ν. 4213/2013 (υγεία), ν. 4186/2013, ν. 4957/2022, ΕΕΤТ).
- **6 new languages** for the interface and documents (the 28th language —
  Dutch, Swedish, Norwegian Bokmål, Danish, Finnish, Greek): UI dictionaries
  for all 28 locales, long dates ("1 januari 2026", "15 mars 2026",
  "1. januar 2026", "1. marts 2026", "1. tammikuuta 2026" — partitive,
  "1 Ιανουαρίου 2026" — genitive).
- **National formatting standards** for the 8 new countries: NEN 4005
  practice (Netherlands), trilingual conventions (Belgium), the practice of
  the Código do Procedimento Administrativo (Portugal), Myndigheternas
  skrivregler/Språkrådet (Sweden), Språkrådet recommendations (Norway),
  Dansk Sprognævn (Denmark), Kirjesuositukset/Kotimaisten kielten keskus
  (Finland), the practice of Greece's government agencies — 25 mm margins,
  12 pt, block style.
- Official portals in the country cards: Rijksoverheid + MijnOverheid
  (DigiD), belgium.be + SocialSecurity (itsme), gov.pt + ePortugal
  (Chave Móvel Digital), Skatteverket + Försäkringskassan (BankID),
  Altinn + NAV (MinID), borger.dk + skat.dk (MitID), Suomi.fi + Kela
  (online banking), gov.gr + AADE (Taxisnet).
- **Wave 5: 8 countries with advanced bureaucracy** — the catalog grew from
  22 to 30 countries and from 798 to 1054 templates (32 per new country):
  **United Kingdom** (GOV.UK; Employment Rights Act 1996, Working Time
  Regulations 1998, Consumer Rights Act 2015, CPR — letter before claim/small
  claims, TMA 1970), **Canada** (canada.ca; Canada Labour Code, Income Tax
  Act s.165 Notice of Objection, EI/CPP reconsiderations, PIPEDA), **India**
  (india.gov.in; Consumer Protection Act 2019, RTI Act 2005, NI Act s.138,
  BNSS 2023 — FIR and alimony, EPF/EPS, RBI Customer Protection), **Spain**
  (administracion.gob.es; Estatuto de los Trabajadores, Ley 39/2015,
  Ley 3/2014, LGSS, LAU, Ley 41/2002), **Mexico** (gob.mx/PROFECO; LFT,
  CFF — devolución/recurso de revocación, LFPC, CONDUSEF, LFPDPPP),
  **Italy** (italia.gov.it/SPID; Codice Civile, Codice del Consumo,
  L. 241/1990, TUB, Assegno Unico, autocertificazione DPR 445/2000),
  **Switzerland** (ch.ch; OR, SchKG — Rechtsvorschlag 10 days, revDSG 2023,
  AHV/IV/KVG), **Austria** (oesterreich.gv.at; AngG, UrlG, KSchG,
  BAO §§ 212/251, MRG, ASVG, AlVG).
- **Italian** for the interface and documents (the 22nd language): UI
  dictionary, long dates ("15 marzo 2026", the 1st of the month — with the
  ordinal "1º gennaio").
- **National formatting standards** for the 8 new countries: the GOV.UK
  Style Guide practice (United Kingdom, a refUrl to the style-guide), The
  Canadian Style (Canada), Manual of Office Procedure DoPT (India — a 30 mm
  left margin for filing), DIN 5008 practice (Switzerland and Austria),
  conventions with block style (Spain, Italy) and with a first-line indent
  (Mexico).
- Official portals in the country cards: GOV.UK, canada.ca, india.gov.in +
  myGov, administracion.gob.es + Sede electrónica, gob.mx + PROFECO,
  italia.gov.it + SPID, ch.ch, oesterreich.gv.at.
- **National document formatting standards** for all 22 countries: a
  registry in `src/data/standards.ts` — GOST R 7.0.97-2016 (Russia),
  DSTU 4163:2020 (Ukraine, the "3-2-2-1" rule), the Records Management
  Instruction (Belarus), DIN 5008 Form A (Germany), GB/T 9704-2012 (China,
  margins 37/35/28/26 and 仿宋 16 pt), 공문서 작성 및 관리규정 (South Korea),
  Manual de Redação da Presidência (Brazil), US business letter block
  format + The Bluebook (USA), Australian Government Style Manual,
  Resmî Yazışma Yönetmeliği (Turkey), and honest conventions for countries
  without a mandatory standard.
- The .docx/.pdf generators apply the country standard's page margins, base
  font size and first-line indent (US/Germany/France use block style without
  a first-line indent, as is customary); the form shows "Document
  formatting: …" with a hint about what the standard requires.
- The weekly link-check job now also checks the standards' sources.
- Procedural requisite checklists (Russia) as automated tests: lawsuits —
  Art. 131 of the Civil Procedure Code of the Russian Federation (the court,
  the parties, the prayer for relief, attachments), court orders — Art. 124,
  appeals — Art. 320/322; a structural requisite can no longer go missing.
- **Templates based on official forms — public domain only.** USA: a motion
  to waive court costs based on the official AO 240 form (28 U.S.C. § 1915),
  a housing discrimination complaint based on the HUD-903 form (Fair Housing
  Act), a tax-related identity theft affidavit based on IRS Form 14039, a
  letter to a debt collector — disputing the debt and stopping the calls
  (FDCPA, 15 U.S.C. §§ 1692c, 1692g). Russia: an objection to a court order
  (Art. 128–129 of the Civil Procedure Code of the Russian Federation) and a
  motion to set aside a default judgment (Art. 233–244 of the Civil
  Procedure Code of the Russian Federation) — written from the statutory
  norms; commercial "samples" (ConsultantPlus, amulex and the like) were
  deliberately not copied. Catalog: 798 templates (USA 35, Russia 104).

### Changed

- PDF for Russia: right margin 15 mm → 10 mm — unification with docx per
  GOST R 7.0.97-2016 (the discrepancy had existed since v0.5.1).
- README/package.json: "22 countries" → "38 countries"; the template base
  description expanded with the laws of the new countries.

## [0.5.1] — 2026-10-21

A wave of applications under the Labor Code of the Russian Federation. The
starting point was the first user's request on "work": days off to care for a
disabled child, childcare leave for a child up to 1.5–3 years old, consent to
work on days off and public holidays. Titles and formatting were checked
against the Labor Code, and then the set was brought to full coverage of the
employee's basic rights: an application for everything the employee is
entitled to under the code. Along the way, the documents were brought into
line with GOST R 7.0.97-2016 page margins.

### Added

- **29 templates under the Labor Code of the Russian Federation** (Russia:
  73 → 102 templates), all with a legal basis (code articles) in the text:
  - requested by the first user: extra days off to care for a disabled child
    (Art. 262 + Government Decree No. 1720 — 4 paid days per month upon a
    written application), childcare leave for a child up to 1.5/3 years
    (Art. 256), consent to work on a day off or public holiday (Art. 113,
    paid per Art. 153);
  - leaves: maternity leave (Art. 255), postponement (Art. 124), extension
    due to sick leave, study leave (Art. 173), recall from leave (Art. 125),
    compensation for unused leave (Art. 126);
  - working time: overtime (Art. 99/152), night work (Art. 96/154),
    part-time work (Art. 93), schedule change (Art. 100/102), a compensatory
    day off for working on a day off (Art. 153);
  - family and children: 4 unpaid days in the cases of Art. 263, reduced
    hours for caregiving (Art. 93/256), breastfeeding breaks (Art. 258);
  - hiring and transfers: admission to work (Art. 64/68), transfer
    (Art. 72, 72.1/77), combining positions (Art. 60.2/151), remote work
    (Art. 312.1–312.9);
  - termination and documents: termination by mutual agreement (Art. 78),
    withdrawal of the resignation letter (Art. 80), issuance of documents
    upon dismissal (Art. 62/84.1/140), a salary certificate (Art. 62), a
    certificate of earnings for 2 years (Federal Law No. 255-FZ), СТД-Р
    (Art. 62/66.1);
  - rights protection: a claim for unpaid wages (Art. 136/142/236), a
    complaint to the State Labor Inspectorate (Art. 356–358).
- Subgroups in the "Work" catalog: "Hiring and Transfer", "Working Time and
  Schedule", "Family and Children: Guarantees" — they are not shown for
  other countries (empty subgroups are hidden).
- Tests `tests/work-tk.test.ts` (12 checks): Labor Code articles in the
  legal bases, correct CONSENT/APPLICATION headings, a right-aligned header
  and signature/date lines, catalog subgroups.

### Changed

- docx formatting brought into line with GOST R 7.0.97-2016: right margin
  15 mm → 10 mm (a 30 mm left margin for long-term archival storage,
  20 mm top/bottom margins and a 1.25 cm first-line indent were already in
  place).

## [0.5.0] — 2026-10-21

A wave of "grounded" templates — the things a person takes to court, to the
district police officer or to the management company — plus two conveniences
from our own feedback: documents used to be saved silently to "Downloads"
(easy to mistake for a broken button), and catalog integrity and build runs
are now verified by tests before a release, not after.

### Added

- **Wave 4 — "grounded" templates, +110 items** (653 → 763): a complaint/
  application about a noisy neighbor, neighbors over land plots, disputes
  with the management company and homeowners' association, the traffic
  police (GIBDD), IOUs for everyday situations and more — under the rules of
  each of the 22 countries.
- A "Where to save" dialog for .docx/.pdf in the desktop version (Electron
  `showSaveDialog`): "Documents" by default, file-type filters; the path is
  no longer silent.
- Unit tests (44): catalog structure and integrity, docx/pdf generation,
  value substitution and long dates in 21 interface languages, a regression
  for the `app://` resolver; a smoke launch of the Electron window
  (`--smoke`) with DOM checks.
- CI: tests and smoke before the release build — a red test cancels the
  release; a weekly job checking the catalog's external links.

### Fixed

- `release.yml`: a `name` with a colon broke the YAML parser
  (startup_failure) — a repeat of the known 0.1.x incident; quoted again.

## [0.4.0] — 2026-10-20

The version that revived the Windows build: the app started, but the process
hung without a window. In parallel — a rebranding (the Z logo was left over
from the template project and was replaced by the Android version's icon) and
two content waves.

### Fixed

- **Desktop launch**: recursion in the `app://` protocol handler (a fetch
  within its own protocol) — the process started and hung without a window,
  which on Windows looked like "it won't start". Files are now served via
  `pathToFileURL`, and `loadURL` has an error handler with a clear message.
- Security: Electron 38 → 44 and electron-builder 26.15.3 — the high
  vulnerabilities from dependabot are closed; the CI workflows got explicit
  `permissions` (code scanning alerts #4, #5).

### Added

- **A wave of lawsuits, +62 templates** (410 → 472): alimony, divorce,
  property division, debt collection, traffic accidents, consumer rights
  protection — under each country's law.
- **Wave 3 — taxes/banks and social security/pensions, +90 templates**
  (472 → 653).
- Icon and splash from the Android version instead of the Z logo, favicon
  `public/logo.png`.

## [0.3.0] — 2026-10-20

An Android-polishing release: three defects that made the app look "raw" on
a phone, plus a big coverage step — an interface in the languages of all
catalog countries and 145 new templates.

### Fixed

- **Android: saving documents** — `<a download>` does not work in a WebView;
  the file is now written to the cache and opened via the system "Share"
  menu.
- **Android: status bar** — the interface no longer extends under the system
  bar (opt-out from Android 15 edge-to-edge, brand color, `adjustResize`).
- **Android: Back button** — navigates the screen stack instead of
  minimizing the app.
- `titleDoc` for 55 non-ru/en templates: it dropped off when blocks were
  edited, and new ones were added without it; `check-data` is green again.

### Added

- **The interface translated into 21 languages** (the languages of all
  catalog countries), RTL support.
- **Catalog 265 → 410**: lawsuits (alimony, divorce, property division,
  debts, traffic accidents, consumer protection), paid medical services in
  state hospitals, complaints to government agencies, tax deductions and
  objections, banking disputes, benefits.
- Onboarding: choosing a country scrolls the screen to the "Start" button.
- A probe workflow for diagnosing macOS runners; the release is published
  without waiting for the macOS job's queue.

## [0.2.0] — 2026-10-19

An architectural reversal: the server-based 0.1.3 required running the app
on your own server — 0.2.0 works fully offline, with documents assembled
right on the device. Plus the catalog expanded from 10 to 22 countries.

### Changed

- **Standalone architecture**: .docx/.pdf generation on the device, a static
  Next.js export, the catalog as embedded data with no server or database;
  installation comes down to "download — open".
- Documents per each country's standards: the Labor Code of the Russian
  Federation and the Consumer Rights Protection Law, the Labor Codes of
  Kazakhstan/Belarus, Ukraine's Code of Labor Laws (KZpP), BGB and
  Bundesurlaubsgesetz, Code du travail, Kodeks pracy, 劳动合同法,
  労働基準法, 근로기준법, İş Kanunu No. 4857, CLT and CDC, Fair Work Act
  and others.

### Added

- **Catalog 10 → 22 countries**, 21 states added: Kazakhstan, Belarus,
  Ukraine, Uzbekistan, Kyrgyzstan, Tajikistan, Armenia, Azerbaijan,
  Moldova, USA, Germany, France, Poland, China, Japan, South Korea, Turkey,
  Israel, Brazil, Argentina, Australia.
- PDF fonts: Noto Serif subsets for Chinese/Japanese/Korean, an RTL engine
  for Hebrew with compensation for fontkit's reversal.
- Web version deployment: instructions for nginx/Apache/GitHub Pages and
  examples for Caddy, Docker, Cloudflare Pages (`deploy/README-DEPLOY.txt`).

## [0.1.3] — 2026-10-19

The first published version (0.1.0–0.1.2 remain in the commit history:
release runs failed on pipeline setup — accounted for in the notes below).
A server-side web application (Next.js 16 + SQLite): a catalog of
applications, complaints, claims, lawsuits, IOUs, powers of attorney and
requests to government agencies for Russia and 9 CIS countries; the
interface is Russian/English, and the document language is the official
language of the selected country; export to .docx (Times New Roman 14 pt,
margins per GOST R 7.0.97-2016, 1.5 line spacing) and .pdf; warnings for
"handwriting only" templates and government portal cards (Gosuslugi, Diia,
eGov, Tunduk, myGov).

### Technical details

Release pipeline experience gathered by these five commits and never
repeated since: SHA-pinning GitHub Actions to literal values (the env
context in `uses` is not evaluated at parse time); the APK `versionCode`
from the CI run number (`fetch-depth: 1` broke the commit count, so updates
did not install over old APKs); bun does not run `postinstall` — an explicit
`prisma generate`; a standalone `app/package.json` without `main` overwrote
the root manifest for electron-builder (entry not found); the desktop
release artifact included `win-unpacked` — only the installer files kept.

[0.5.1]: https://github.com/RVMXL/DocGen/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/RVMXL/DocGen/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/RVMXL/DocGen/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/RVMXL/DocGen/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/RVMXL/DocGen/compare/v0.1.3...v0.2.0
[0.1.3]: https://github.com/RVMXL/DocGen/tree/v0.1.3
