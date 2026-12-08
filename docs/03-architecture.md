# Архитектура

## CR-1

```mermaid
flowchart TD
    U[Пользователь] --> F[MyEntries.tsx: фильтр]
    F --> A[shared/api.ts: HTTP GET]
    A --> B[get_all_entries: проверка прав и параметров]
    B --> D[(Entry: MySQL)]
    D --> C[Точное сравнение тегов — изменение CR-1]
    C --> P[Подсчёт total и пагинация]
    P --> F
```

Основание: [карта функций ЛР1](00-project.md), [модели ЛР2](01-requirements.md#4-модели-системы).

| Компонент | Реализация | Изменение |
|---|---|---|
| Экран списка | [MyEntries.tsx](../frontend/src/pages/entries/MyEntries.tsx) | Нет |
| HTTP-клиент | [api.ts](../frontend/src/shared/api.ts) | Нет |
| API списка | [entries.py](../backend/app/api/v1/entries.py), `get_all_entries`, `_tags_to_list` | Точное сравнение до пагинации |
| Модель | [entry.py](../backend/app/models/entry.py), `Entry.tags` | Нет, строка с разделителем-запятой |
| Тесты | [test_entry_tag_filter.py](../tests/integration/test_entry_tag_filter.py) | Новые проверки |

[Разбор CR-1](02-validation.md#cr-1-точная-фильтрация-записей-по-тегам).
