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
- 2026-12-17 — второй раунд расширения: 1321 банк в data/banks.csv / 179 стран, 1331 запись README, 10 секций.
  +663 записи: центробанки 72→173, коммерческие банки Америк/Европы, Азия-Пасифик, Ближний Восток и Африка,
  Европа/Балканы/СНГ/ЦА, Америка; типы: central 173, commercial 997, investment 45, neobank 68, private 26,
  supranational 12. build/validate/lint ok; 0 dead ссылок. Подробности — logs/session-journal.md.

## Активно
- check_links (2026-12-17, второй раунд): 1331 ссылка — 1024 ok, 152 blocked, 0 dead, 155 errors (в основном no response / 5xx / SSL при concurrency 40; домены вроде Alfa-Bank, Sovcombank, Bank of Baroda, ABN AMRO и др. — сетевая недоступность/блокировки) — при случае перепроверить с другим IP и меньшей конкурентностью.
- В README не включены намеренно: Samsung Securities (URL отдаёт 410), Raymond James (no response), Kutxabank (404 для UA чекера), дубли Bank of China Ltd, Sumitomo Mitsui Trust Group, Woori Financial; удалены с 404/410: Indian Overseas Bank, Gorenjska banka, Alpha Bank Albania, Yelo Bank.
- Verify молдавских сайтов: FinComBank и Agroindustriabank добавлены (живые); Moldindconbank / eurocreditbank.md / bcr.md недоступны — не добавлять.
- Осталось: точечно добить страны с 1–3 банками, private/investment-банки и проверить error-ссылки с другого IP.

## Чего не делать
- Не править `data/banks.csv` руками — он генерится, править seeds.
- Не смешивать investment-bank в секцию Global banks.

## Правила
См. `AGENTS.md` → «Память между сессиями».