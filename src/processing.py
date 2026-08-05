"""Модуль обработки банковских операций."""

from typing import List, Dict


def filter_by_state(
        operations: List[Dict[str, str]],
        state: str = "EXECUTED"
) -> List[Dict[str, str]]:
    """
        Возвращает список операций, у которых ключ 'state'
        соответствует переданному значению.

        Args:
            operations: Список словарей-операций.

            state: Статус операции для фильтра. По умолчанию — EXECUTED.
                Функция вернёт только те операции, где значение ключа 'state'
                совпадает со значением этого аргумента.

        Returns:
            Новый отсортированный список операций.
        """
    # Используем генератор списков для создания нового списка из подходящих операций.
    return [op for op in operations if op.get("state") == state]


def sort_by_date(
        operations: List[Dict[str, str]],
        reverse: bool = True
) -> List[Dict[str, str]]:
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
    # Сортировка происходит по строковому значению ключа date.
    # Для формата ISO8601 это работает корректно без преобразования в datetime.
    return sorted(operations, key=lambda x: x["date"], reverse=reverse)
