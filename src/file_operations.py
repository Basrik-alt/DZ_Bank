"""
Модуль для чтения финансовых операций из CSV и Excel файлов.
"""

import csv
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

from src.logger_config import setup_logger

# Настраиваем логгер для модуля
logger = setup_logger('file_operations', 'file_operations.log')


def read_transactions_from_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Читает финансовые операции из CSV-файла.

    Аргументы:
        file_path (str): Путь к CSV-файлу.

    Возвращает:
        List[Dict[str, Any]]: Список словарей с данными о транзакциях.
                               Если файл не найден или поврежден,
                               возвращает пустой список.

    Пример:
        >>> read_transactions_from_csv("data/transactions.csv")
        [{'id': 1, 'amount': '100.00', ...}, ...]
    """
    try:
        path = Path(file_path)
        if not path.exists():
            logger.error(f"Файл не найден: {file_path}")
            return []

        # Читаем CSV с помощью pandas
        df = pd.read_csv(file_path)

        # Проверяем, что данные не пустые
        if df.empty:
            logger.warning(f"Файл {file_path} пустой")
            return []

        # Преобразуем DataFrame в список словарей
        result = df.to_dict('records')

        logger.info(f"Успешно прочитано {len(result)} транзакций из CSV: {file_path}")
        logger.debug(f"Первые 3 транзакции: {result[:3]}")

        return result

    except pd.errors.EmptyDataError:
        logger.error(f"Файл {file_path} пустой или содержит только заголовки")
        return []
    except pd.errors.ParserError as e:
        logger.error(f"Ошибка парсинга CSV файла {file_path}: {e}")
        return []
    except Exception as e:
        logger.error(f"Неожиданная ошибка при чтении CSV файла {file_path}: {e}")
        return []


def read_transactions_from_excel(file_path: str) -> List[Dict[str, Any]]:
    """
    Читает финансовые операции из Excel-файла (.xlsx).

    Аргументы:
        file_path (str): Путь к Excel-файлу.

    Возвращает:
        List[Dict[str, Any]]: Список словарей с данными о транзакциях.
                               Если файл не найден или поврежден,
                               возвращает пустой список.

    Пример:
        >>> read_transactions_from_excel("data/transactions_excel.xlsx")
        [{'id': 1, 'amount': '100.00', ...}, ...]
    """
    try:
        path = Path(file_path)
        if not path.exists():
            logger.error(f"Файл не найден: {file_path}")
            return []

        # Читаем Excel с помощью pandas
        df = pd.read_excel(file_path)

        # Проверяем, что данные не пустые
        if df.empty:
            logger.warning(f"Файл {file_path} пустой")
            return []

        # Преобразуем DataFrame в список словарей
        result = df.to_dict('records')

        logger.info(f"Успешно прочитано {len(result)} транзакций из Excel: {file_path}")
        logger.debug(f"Первые 3 транзакции: {result[:3]}")

        return result

    except FileNotFoundError:
        logger.error(f"Файл не найден: {file_path}")
        return []
    except ValueError as e:
        logger.error(f"Ошибка при чтении Excel файла {file_path}: {e}")
        return []
    except Exception as e:
        logger.error(f"Неожиданная ошибка при чтении Excel файла {file_path}: {e}")
        return []
