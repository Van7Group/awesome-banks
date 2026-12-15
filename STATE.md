# STATE — awesome_banks

Читать первым делом в новой сессии. Обновлять в конце задачи.
Журнал: `logs/session-journal.md`.

## Проект
awesome_banks — awesome-список банков на GitHub (Van7Group/awesome-banks, public).

## Закрыто
- 2026-12-15 — создан репозиторий и запушен в Van7Group/awesome-banks (баннер орги):
  README (awesome-формат, 8 секций, 173 записи), lint.py + validate.py +
  check_links.py (0 мёртвых из 130), seeds (центробанки 72 + 5 supranational, Молдова 9, необанки 11, private 7,
  мировые и региональные), data/banks.csv — 250 банков, 74 страны, + docs/index.md.
  Импорт: finance kind bank/investment-bank из ../awesome_companies.

## Активно
- 8 ошибок "no response" в check_links (bankcomm, bmo, ccb, energobank, houlihanlokey, woorifg, kaspi, resbank, cbc.gov.cy, bqk-kosova.org) — региональные блоки, проверить с другого IP.
- Verify молдавских сайтов (часть доменов не проверялась).

## Чего не делать
- Не править `data/banks.csv` руками — он генерится, править seeds.
- Не смешивать investment-bank в секцию Global banks.

## Правила
См. `AGENTS.md` → «Память между сессиями».