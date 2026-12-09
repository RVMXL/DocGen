# Чек-лист релиза DocGen

Порядок выпуска версии (проверено на v0.4.0…v0.6.1; INFRA-5, аудит).

## 1. Подготовка

- [ ] Все запланированные находки `docs/audit-fix-plan.csv` закрыты
      (столбец `status` = `done`) либо отложены осознанно.
- [ ] Гейт локально: `bun test` · `bun tools/check-data.ts` ·
      `bunx tsc --noEmit` · `bunx next build` — зелёные.
- [ ] Эмпирическая проверка PDF: сэмплы zh/ru через `pdftoppm`/`pdftotext`
      (скрипт `tools/emit-pdf-samples.ts` — в репозитории).

## 2. CHANGELOG и версии

- [ ] `CHANGELOG.md`: секция `## [X.Y.Z] — ГГГГ-ММ-ДД` заполнена по волнам;
      формат = источник примечаний релиза (release.yml извлекает её
      автоматически, fail-fast при отсутствии).
- [ ] `docs/RELEASE-X.Y.Z.md` (EN) и `docs/RELEASE-X.Y.Z.ru.md` (RU)
      созданы с переключателем языка в шапке — на русский файл ссылается
      тело релиза.
- [ ] `package.json` → `"version": "X.Y.Z"` и `desktop/package.json` —
      та же версия (тест-гейт structure.test.ts ловит рассинхрон).
- [ ] Коммит `release: vX.Y.Z — …` → push в `main`.

## 3. Тег и публикация

- [ ] `git tag vX.Y.Z && git push origin vX.Y.Z` — запускает release-конвейер
      (сборки Windows/Linux/macOS/Android/web одним выпуском, `prerelease`).
- [ ] Тело релиза = переключатель языка + секция CHANGELOG + блурб об
      артефактах + «Full Changelog» (generate_release_notes); заголовок
      `# DocGen X.Y.Z — …` дописывается в тело после публикации.
- [ ] macOS .dmg досылается mac-джобой после публикации релиза —
      дождаться появления артефакта на странице релиза.
- [ ] Проверка страницы релиза: артефакты на месте, примечания = CHANGELOG.

## 4. После релиза

- [ ] CI на `main` зелёный.
- [ ] Dependabot-PR'ы просмотрены (SEC-2).
- [ ] Обновить таблицу поддерживаемых версий в `SECURITY.md`, если
      меняется минорная линия.
