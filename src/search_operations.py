"""
Модуль для поиска по транзакциям и подсчета категорий.
"""

import re
from collections import Counter
from typing import Any, Dict, List

from src.logger_config import setup_logger

# Настраиваем логгер
logger = setup_logger("search_operations", "search_operations.log")


def filter_transactions_by_description(
    transactions: List[Dict[str, Any]], search_string: str
) -> List[Dict[str, Any]]:
    """
    Фильтрует транзакции по наличию строки поиска в описании.

    Аргументы:
        transactions (List[Dict[str, Any]]): Список словарей с транзакциями.
        search_string (str): Строка для поиска.

    Возвращает:
        List[Dict[str, Any]]: Список транзакций, у которых в описании
                               есть искомая строка.

    Пример:
        >>> transactions = [
        ...     {"description": "Перевод организации"},
        ...     {"description": "Открытие вклада"}
        ... ]
        >>> filter_transactions_by_description(transactions, "Перевод")
        [{"description": "Перевод организации"}]
    """
    if not transactions:
        logger.warning("Передан пустой список транзакций")
        return []

    if not search_string:
        logger.warning("Строка поиска пуста")
        return []

    try:
        # Создаем регулярное выражение для поиска (регистронезависимый)
        pattern = re.compile(re.escape(search_string), re.IGNORECASE)

        result = [
            transaction
            for transaction in transactions
            if pattern.search(transaction.get("description", ""))
        ]

        logger.info(f"Найдено {len(result)} транзакций по запросу '{search_string}'")
        logger.debug(f"Результат поиска: {result}")

        return result

    except re.error as e:
        logger.error(f"Ошибка регулярного выражения: {e}")
        return []


def count_transactions_by_categories(
    transactions: List[Dict[str, Any]], categories: List[str]
) -> Dict[str, int]:
    """
    Подсчитывает количество транзакций по категориям.

    Аргументы:
        transactions (List[Dict[str, Any]]): Список словарей с транзакциями.
        categories (List[str]): Список категорий для подсчета.

    Возвращает:
        Dict[str, int]: Словарь {категория: количество_операций}.

    Пример:
        >>> transactions = [
        ...     {"description": "Перевод организации"},
        ...     {"description": "Открытие вклада"},
        ...     {"description": "Перевод с карты на карту"}
        ... ]
        >>> categories = ["Перевод", "Вклад"]
        >>> count_transactions_by_categories(transactions, categories)
        {"Перевод": 2, "Вклад": 1}
    """
    if not transactions:
        logger.warning("Передан пустой список транзакций")
        return {category: 0 for category in categories}

    if not categories:
        logger.warning("Передан пустой список категорий")
        return {}

    try:
        # Создаем счетчик для подсчета категорий
        counter = Counter()

        for transaction in transactions:
            description = transaction.get("description", "")
            for category in categories:
                # Ищем категорию в описании (регистронезависимо)
                if re.search(re.escape(category), description, re.IGNORECASE):
                    counter[category] += 1
                    break  # Если категория найдена, переходим к следующей транзакции

        # Преобразуем Counter в обычный словарь
        result = dict(counter)

        # Добавляем категории, которые не встретились (с 0)
        for category in categories:
            if category not in result:
                result[category] = 0

        logger.info(f"Подсчет категорий завершен: {result}")
        logger.debug(f"Результат подсчета: {result}")

        return result

    except Exception as e:
        logger.error(f"Ошибка при подсчете категорий: {e}")
        return {category: 0 for category in categories}
