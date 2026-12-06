# Security Policy

Русский: [SECURITY.ru.md](SECURITY.ru.md)

## Supported Versions

| Version | Support |
| --- | --- |
| 0.6.x  | ✅ current |
| < 0.6  | ❌ unsupported |

## Reporting a Vulnerability

Use **GitHub private vulnerability reporting** (Security → Advisories → "Report a vulnerability") in this repository — it is a confidential channel. Do not use public issues for vulnerability reports.

The response comes within 14 days; after a fix is released, a release and advisories are published.

## DocGen Security Model

### No-server architecture

Since 0.2.0 (the current architecture — 0.6.x) DocGen is a **static client-side application** (web/Android/desktop):

- The template catalog is static data embedded in the app.
- Generation of .docx/.pdf runs on the user's device (docx, pdf-lib).
- Backend, API, database and authentication are absent by design.
- The app does not send user data anywhere; the only outbound navigations are the official government portals linked on the cards (on an explicit user click).

### Attack surface

- **Compromised dependencies**: the CI build is reproducible (`bun.lock`), all `actions/` in the workflows are pinned by SHA-256, release publishing — only from the repository's CI.
- **Android signing**: the APK is signed with an upload key that exists only in GitHub Secrets (base64) and in the owner's local backup. The workflow has a built-in SHA-256 pin of the key and certificate — substituting the secret or the key halts the build. The key never gets into git (see `.gitignore`).
- **Desktop (Electron)**: `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, external links open in the system browser. The app is not signed with a commercial certificate (SmartScreen/Gatekeeper warn about it) — verify the SHA-256 of the files against the release's `SHA256SUMS.txt`.
- **Web deployment**: static files; HTTPS hosting and CSP headers at the administrator's discretion are recommended, for example:
  `Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'`
  (inline styles are needed by the Next.js print styles).

### Known limitations

- Data entered into the forms is stored only in the page's memory and localStorage (the onboarding language/country); on shared computers it stays local but is not protected against local access to the browser profile.
- The printable forms are not legal advice; verify the currency of the details and provisions against the countries' official sources.

## Rights

All rights reserved. This code is for viewing purposes only. You are not allowed to use, copy, distribute, or modify this code.
