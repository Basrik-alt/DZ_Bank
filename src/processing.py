"""Модуль обработки банковских операций."""

import typing

# Типы указываются прямо в аннотациях, а не через import List / Dict.
def filter_by_state(operations: "list[dict[str, str]]",
                    state: str = "EXECUTED") -> list[dict[str, str]]:
    """
    Возвращает список операций, у которых ключ 'state'
    соответствует переданному значению И дата НЕ пустая.

    Args:
        operations: Список словарей-операций.
        state: Статус операции для фильтра. По умолчанию — EXECUTED.

    Returns:
        Новый отсортированный список операций.
    """
    # Мы исключаем операции без даты, чтобы они не попадали в сортировку.
    return [op for op in operations if op.get("date") and op["state"] == state]


def sort_by_date(operations: "list[dict[str, str]]",
                 reverse: bool = True) -> list[dict[str, str]]:
    """
    Сортирует список операций по дате без преобразования её в datetime.

    Args:
        operations: Список словарей-операций. Каждый словарь должен содержать
                   ключ 'date', формат даты ISO8601.
        reverse: Порядок сортировки. Если True — от новых к старым,
                если False — от старых к новым. Значение по умолчанию — True.

    Returns:
        Отсортированный список операций.
    """
    # Так как мы уже отфильтровали операции без даты в предыдущем шаге,
    # здесь можно просто использовать x['date'], т.к. там всегда будет строка.
    return sorted(operations, key=lambda x: x["date"], reverse=reverse)
