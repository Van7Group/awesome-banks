# STATE — awesome_banks

Читать первым делом в новой сессии. Обновлять в конце задачи.
Журнал: `logs/session-journal.md`.

## Проект
awesome_banks — awesome-список банков на GitHub (FindLyTen/awesome_banks, public).

## Закрыто
- 2026-12-15 — создан репозиторий: README (awesome-формат, 6 секций, ~90 записей),
  seeds (4 YAML: центробанки 24, Молдова 10, необанки 9, мировые 19),
  scripts (build/validate/check_links), workflows (validate, links),
  CONTRIBUTING, LICENSE CC0, data/banks.csv (174 банка: 113 импортировано из
  ../awesome_companies + 61 из seeds). Валидация проходит.

## Активно
- Прогнать `scripts/check_links.py` по README и починить мёртвые ссылки.
- Verify молдавских сайтов (часть доменов не проверялась).

## Чего не делать
- Не править `data/banks.csv` руками — он генерится, править seeds.
- Не смешивать investment-bank в секцию Global banks.

## Правила
См. `AGENTS.md` → «Память между сессиями».