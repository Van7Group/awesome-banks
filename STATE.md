# STATE — awesome_banks

Читать первым делом в новой сессии. Обновлять в конце задачи.
Журнал: `logs/session-journal.md`.

## Проект
awesome_banks — awesome-список банков на GitHub (Van7Group/awesome-banks, public).

## Закрыто
- 2026-12-15 — создан репозиторий и запушен в Van7Group/awesome-banks (баннер орги):
  README (awesome-формат, 7 секций, 130 записей), lint.py + validate.py +
  check_links.py (0 мёртвых из 130), seeds (центробанки 45, Молдова 9, необанки 9,
  мировые и региональные), data/banks.csv — 211 банков, 51 страна, + docs/index.md.
  Импорт: finance kind bank/investment-bank из ../awesome_companies.

## Активно
- 6 ошибок "no response" в check_links (bankcomm, bmo, ccb, energobank, houlihanlokey, woorifg, kaspi) — региональные блоки, проверить с другого IP.
- Добавить ресурсы (FSB, FRED, ECB Data Portal) и необанки с лицензией (OakNorth, Allica).
- Verify молдавских сайтов (часть доменов не проверялась).

## Чего не делать
- Не править `data/banks.csv` руками — он генерится, править seeds.
- Не смешивать investment-bank в секцию Global banks.

## Правила
См. `AGENTS.md` → «Память между сессиями».