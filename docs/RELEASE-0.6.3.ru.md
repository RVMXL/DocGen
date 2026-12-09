# DocGen 0.6.3 — Фикс сохранения документов на десктопе, новая иконка, social preview на английском

[English](https://github.com/RVMXL/DocGen/blob/main/docs/RELEASE-0.6.3.md) | Русский

### Исправлено

- **Десктоп (Electron): созданные документы не сохранялись (Windows / Linux / macOS)** —
  в Electron 44+ вызов `event.preventDefault()` в обработчике `will-download`
  отменяет загрузку немедленно (`session.cc: item->Cancel(true) +
  item->Remove()`). Прежний паттерн — preventDefault, затем асинхронный диалог
  сохранения, затем `item.setSavePath()` уже на мёртвом item — молча терял файл,
  а рендерер показывал тост об успехе. Теперь диалог показывается синхронно
  (`dialog.showSaveDialogSync`) внутри колбэка, путь задаётся до выхода из
  обработчика; `preventDefault` используется только при отказе пользователя.
  Проверено на headless-стенде Electron 44 (blob через кастомный протокол
  `app://`); в tests/structure.test.ts добавлен анти-регресс.

### Изменено

- **Новая иконка приложения** — вместо дефолтной иконки Capacitor, в тех же
  оттенках (тёмный графит + белый): лист документа с загнутым уголком.
  Перегенерирована для всех плотностей (Android `mipmap-*`: launcher / round /
  adaptive foreground, фон adaptive-иконки #FFFFFF → #2D2D2D), десктоп
  `icon.png`/`icon.ico` (16–256), favicon `public/logo.png`, мастер
  `@capacitor/assets` (`mobile-assets/icon-only.png`). Воспроизводимо:
  `python3 tools/make-icons.py`.
- **Social preview на английском** — `.github/social-preview.png`
  перегенерирован на английском (основной язык репозитория): тот же глиф
  документа, теглайн и реальные цифры каталога (38 стран, 1295 шаблонов).
  Воспроизводимо: `python3 tools/make-social-preview.py`.
- **Ссылки** — URL портала au-gov-accc обновлён после перестройки сайта ACCC
  (`about-us/contact-us-or-report-an-issue`, веб-верифицировано); гейт
  check-links в CI снова зелёный.

---

Самодостаточные сборки для всех платформ: интернет и сервер НЕ нужны,
документы генерируются прямо на устройстве.

**Windows / Linux / macOS** — настольные приложения (Electron).
**Android** — приложение (APK), работает полностью офлайн.
**Web** — статический сайт: распакуйте и разверните на любом хостинге
(nginx, Apache, GitHub Pages — см. README → «Развёртывание web-версии»).

Контрольные суммы SHA-256 — в файле `SHA256SUMS.txt` в составе релиза.
Android подписан стабильным ключом: SHA-256 сертификата — в README (раздел «Android»).


**Full Changelog**: https://github.com/RVMXL/DocGen/compare/v0.6.2...v0.6.3
