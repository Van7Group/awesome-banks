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
- 2026-12-17 — масштабное расширение: 658 банков в data/banks.csv / 102 страны, 668 записей README, 10 секций.
  Новые секции: Supranational and development banks, Islamic banks; подсекции Global banks: Middle East and Africa,
  United States regional banks; Eastern Europe and the Caucasus → Emerging Europe and Central Asia.
  Новые seed-файлы: supranational_banks, investment_banks, islamic_banks, europe_banks, americas_banks,
  asia_pacific_banks, middle_east_africa_banks; расширены regional_banks, neobanks, private_banks, moldova_banks.
  Подробности — logs/session-journal.md.

## Активно
- check_links (2026-12-17): 668 ссылок — 574 ok, 63 blocked, 0 dead, 31 errors (Kaspi, BMO, Bank of Beijing, Energobank, Bank of Jiangsu 412 и др. — no response / 5xx / 412, региональные блокировки) — при случае проверить с другого IP.
- В README не включены намеренно: Samsung Securities (URL отдаёт 410), Raymond James (no response), Kutxabank (404 для UA чекера), дубли Bank of China Ltd, Sumitomo Mitsui Trust Group, Woori Financial.
- Verify молдавских сайтов: FinComBank и Agroindustriabank добавлены (живые); Moldindconbank / eurocreditbank.md / bcr.md недоступны — не добавлять.

## Чего не делать
- Не править `data/banks.csv` руками — он генерится, править seeds.
- Не смешивать investment-bank в секцию Global banks.

## Правила
См. `AGENTS.md` → «Память между сессиями».