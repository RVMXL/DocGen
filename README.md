# DocGen

[Русский](README.ru.md) | English

[![CI](https://github.com/RVMXL/DocGen/actions/workflows/ci.yml/badge.svg)](https://github.com/RVMXL/DocGen/actions/workflows/ci.yml) [![Release](https://github.com/RVMXL/DocGen/actions/workflows/release.yml/badge.svg)](https://github.com/RVMXL/DocGen/releases)

**DocGen** — an app for generating official documents from templates: applications, complaints, claims, lawsuits, receipts, powers of attorney, medical record requests and appeals to government agencies. It works **fully offline**: the catalog is built into the app, and documents (.docx/.pdf) are assembled right on the device — no server, no accounts, no sending data anywhere.

**38 countries** — Russia and the CIS, the USA, the UK, Canada, India, Germany, Austria, Switzerland, France, Spain, Italy, Poland, the Netherlands, Belgium, Portugal, Sweden, Norway, Denmark, Finland, Greece, China, Japan, South Korea, Turkey, Israel, Mexico, Brazil, Argentina, Australia. Each template belongs to exactly one country and is written to its legal standards: the Labor Code and the Consumer Protection Act of the Russian Federation, the Labor Codes of Kazakhstan and Belarus, КЗпП and Закон "Про відпустки", Əmək Məcəlləsi, BGB and Bundesurlaubsgesetz, AngG and KSchG, OR and SchKG, ABGB and MRG, Code du travail and Code de la consommation, Estatuto de los Trabajadores and Ley 3/2014, Codice Civile and Codice del Consumo, Kodeks pracy, BW 7 (the Dutch Burgerlijk Wetboek), Loi du 3 juillet 1978 (Belgium), Código do Trabalho and NRAU (Portugal), Semesterlagen and LAS (Sweden), Ferieloven and Arbeidsmiljøloven (Norway), Ferieloven and Funktionærloven (Denmark), Vuosilomalaki and Työsopimuslaki (Finland), the Greek Civil Code and π.δ. 741/2016, 劳动合同法 and 消费者权益保护法, 労働基準法, 근로기준법, İş Kanunu № 4857 and TKHK № 6502, חוק חופשה שנתית, Employment Rights Act 1996 and Consumer Rights Act 2015, Canada Labour Code and Consumer Protection Act, Employment Rights Act/EPF Act and Consumer Protection Act 2019, CLT and CDC, Ley Federal del Trabajo and LFPC, Ley 20.744 and Ley 24.240, Fair Work Act and Australian Consumer Law.

**Language separation** — DocGen's key rule: the language chosen at first-time setup controls **only the interface** (the languages of all catalog countries). The **country** determines which templates are available and in what language they are generated — in the state language of the selected country (Azerbaijan → the document in Azerbaijani, the interface — whatever you chose).

## How it works

| Stage | What happens |
| --- | --- |
| First-time setup | Two choices: the **interface language** (the languages of all catalog countries) and the **country** (38 countries, search by name, grouped by region). The language is only the language of buttons and labels; the country is the set of templates and the language of future documents |
| Catalog | A category tree: work, courts and legal protection, healthcare, education, mail, utilities, universal documents. The templates of the selected country are shown; each has a type: standard / handwritten only / via a government portal only |
| Form | Fields matching the template (text, date, choice), sample values in the document language; a notice at the top states the language the document will be created in |
| Export | .docx (Times New Roman 14 pt / 宋体 / ＭＳ 明朝 / 바탕 / David, margins per GOST R 7.0.97-2016, 1.5 line spacing) and .pdf (embedded Unicode fonts: Cyrillic, Armenian, Hebrew with BiDi, Chinese, Japanese, Korean); printing — a clean document page |
| Special screens | A red warning for "handwritten only" templates (strict-form blanks); a government portal card with a link for matters that can only be resolved online |

## Key features

- **Per-country catalog** (38 countries) — each country has its own set of templates: applications to an employer (leave, resignation, certificates), pre-trial claims, statements of claim, loan receipts, powers of attorney, applications to a school, complaints about medical care, housing repair demands — plus cards of official government portals (Gosuslugi, eGov, E-Pasluga, Diia, my.gov.uz, Tunduk, e-gov.am, mygov.az, servicii.gov.md, USA.gov, bund.de, GOV.UK, canada.ca, india.gov.in, administracion.gob.es, gob.mx/PROFECO, italia.gov.it/SPID, oesterreich.gv.at, ch.ch, service-public.fr, obywatel.gov.pl, Rijksoverheid/MijnOverheid, belgium.be, gov.pt/ePortugal, Skatteverket/Försäkringskassan, Altinn/NAV, borger.dk/skat.dk, Suomi.fi/Kela, gov.gr/AADE, 12315, Mynaportal, Government24, e-Devlet, gov.il, consumidor.gov.br, Argentina.gob.ar, myGov/ACCC).
- **Document language = the state language of the country** (ru, uk, be, kk, uz, kg, tg, hy, az, ro, de, fr, pl, en, zh, ja, ko, tr, he, pt, es, it, nl, sv, no, da, fi, el): template bodies, sample values and choice options — in the state language; dates are formatted according to the rules of the language ("02 ноября 2026 г." / "2. November 2026" / "15 marzo 2026" / "1 januari 2026" / "1. tammikuuta 2026" / "1 Ιανουαρίου 2026" / "2026年11月2日" / "02.11.2026").
- **Legal grounds**: every template references specific provisions (articles of its country's codes and laws); where the form is handled online — a government portal card instead of a paper template.
- **Three template types**: STANDARD (download and submit), HANDWRITTEN_REQUIRED (a red screen: "to be filled in by hand only" — e.g. the postal money order form 112ЭП or a reconnaissance de dette per Cerfa 15399), GOV_PORTAL_ONLY (a card of the official portal).
- **Export**: .docx and .pdf right in the browser/on the device; the PDF fonts are subsets of Liberation Serif (Cyrillic), FreeSerif (Armenian, Hebrew) and Noto Serif SC/JP/KR (Chinese, Japanese, Korean); Hebrew is handled correctly with text direction (BiDi) taken into account.
- **Autonomy**: not a single network request is needed for the app to work (only deliberate navigations to government portals via links); data never leaves the device.

## Download

Ready-made builds are in the **[Releases](https://github.com/RVMXL/DocGen/releases)** section. A single release is built and published by CI on a push of a `v*` tag. Version history — in [`CHANGELOG.md`](CHANGELOG.md) and the per-version release notes in [`docs/`](docs/).

| Artifact | Platform | What it is |
| --- | --- | --- |
| `DocGen-<ver>-win64-setup.exe` | Windows 10/11 (x64) | Installer: a standalone desktop app |
| `DocGen-<ver>-linux-x64.AppImage` | Linux (x86_64) | Portable build: run it — it works |
| `DocGen-<ver>-linux-x64.deb` | Debian/Ubuntu (x64) | Package for installation |
| `DocGen-<ver>-mac-arm64.dmg` | macOS Apple Silicon (M1–M4) | Standalone app (added to the release by a separate job and may appear a bit later than the rest) |
| `DocGen-<ver>-android.apk` | Android 8.0+ (ARM64) | App, works fully offline |
| `DocGen-<ver>-web.zip` / `.tar.gz` | any OS | Static site: unpack it and deploy it on any hosting (instructions inside: `deploy/README-DEPLOY.txt` and in the repository) |

Document generation runs on the device (docx + pdf-lib in the WebView/browser) — no server is needed on any platform.

**iOS**: no build. Publishing an iPhone app requires an Apple Developer Program account ($99/year), a Mac with Xcode and signing with Apple certificates — installing "outside the App Store" without an account is impossible in principle. Until there is an iOS version, the web version opens in Safari; if an Apple Developer account appears, the build is added to this same release pipeline.

## Deploying the web version

The `DocGen-<ver>-web.zip` archive is plain static files. Any hosting will do:

```nginx
server {
    listen 80;
    server_name docgen.example.com;
    root /var/www/docgen;      # unpacked zip
    index index.html;
    location / { try_files $uri $uri/ /index.html; }
}
```

Caddy, Apache, GitHub Pages, a Docker image with nginx, Cloudflare Pages — examples in [`deploy/README-DEPLOY.txt`](deploy/README-DEPLOY.txt).

## Building from source

Requires [Bun](https://bun.sh) 1.2+ (or Node.js 20+ with npm).

```bash
bun install
bun tools/check-data.ts   # template catalog integrity check
bun run build             # next build → static site into out/
bun run dev               # dev mode at http://localhost:3000
```

The template catalog is static TypeScript modules in `src/data/templates/` (one file per country). Adding a country: a file `src/data/templates/<cc>.ts` + an entry in `src/data/countries.ts` + aggregation in `src/data/catalog.ts`. Check: `bun tools/check-data.ts`.

Android: `bun run build && bunx cap sync android` → `android/` is built in Android Studio or with `./gradlew assembleRelease` (signing — via `keystore.properties`, see `.github/workflows/release.yml`).

Desktop: `bun run build && node tools/prepare-desktop.mjs && cd desktop && npx electron-builder --win|--linux|--mac`.

## Android

- Release APKs are signed with a stable upload key (RSA-4096, 30-year validity). **Certificate SHA-256:** `9F:B0:27:A8:A4:EE:DA:28:13:AF:6A:74:26:1B:B0:87:C0:9B:C7:3B:B0:AF:2B:C0:50:C1:5F:ED:B6:1B:1F:46`. Updates install on top of the installed versions; if the installation warns about the signature — the APK did not come from an official release.
- The key is stored only in the repository's GitHub Secrets; it never gets into git (`.gitignore`). Losing the key = no way to update the app over the installed one, so backing up the key is the owner's responsibility.
- The app needs internet access only to open the government portals linked from the cards; document generation runs offline.

## Security

See [SECURITY.md](SECURITY.md). In short: an app without a backend or authentication, data never leaves the device, signing keys live only in CI Secrets, dependencies are pinned by `bun.lock`.

## Third-party components

Authors and licenses of the libraries used — in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Fonts: Liberation Fonts (OFL), GNU FreeFont (GPL+exception), Noto CJK (OFL).

## Rights

All rights reserved. This code is for viewing purposes only. You are not allowed to use, copy, distribute, or modify this code.

## License

The repository code is proprietary (see [LICENSE](LICENSE)): ready-made builds from Releases may be freely used for their intended purpose, the source code — for review and audit only. Authors and licenses of third-party components — [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md); the font license texts are distributed with the app (`public/fonts/`: OFL-1.1, GPLv3 + font exception).

## Support

If the project turned out to be useful, you can support the author:

* **USDT (TRC-20):** `TCq2uVAyJXj8nhA9vZuE1PPMCVq7zVKUo6`
* **TON / USDT (TON):** `UQCgJWZwDLIZ9DTHslrPIFtrx1grTxR1I9Hm1hlnnlVtkTnG`
* **Monero (XMR):** `47bFVBzXMreKg4TFyFWrS6DPGG762dDnb23a2brw7pXxAHztfBBh1EKjTbCNDmUe4i6TsiLjBVB46b9NYZhJ4hL8QhP5oRy`
* **Bitcoin (BTC):** `bc1qax6cc08q5p0l944de4kapnangzw69nuzd9f53e`
* **Ethereum (ETH):** `0x72f0d50a7b88cc10D48015135215A2b1BD81AD0E`
