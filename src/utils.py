"""
Модуль с утилитами для работы с JSON-файлами.
"""

import json
from pathlib import Path
from typing import Any, Dict, List

from src.logger_config import setup_logger

# Настраиваем логгер для модуля utils
logger = setup_logger("utils", "utils.log")


def read_operations_from_json(file_path: str) -> List[Dict[str, Any]]:
    """
    Читает JSON-файл с данными о финансовых транзакциях.

    Аргументы:
        file_path (str): Путь к JSON-файлу.

    Возвращает:
        List[Dict[str, Any]]: Список словарей с данными о транзакциях.
                               Если файл пустой, содержит не список или не найден,
                               возвращает пустой список.

    Пример:
        >>> read_operations_from_json("data/operations.json")
        [{'id': 441945886, 'state': 'EXECUTED', ...}, ...]
    """
    try:
        # Проверяем существование файла
        path = Path(file_path)
        if not path.exists():
            logger.error(f"Файл не найден: {file_path}")
            return []

        # Читаем и парсим JSON
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Проверяем, что данные - это список
        if not isinstance(data, list):
            logger.error(
                f"Файл {file_path} содержит не список, а {type(data).__name__}"
            )
            return []

        # Фильтруем пустые словари
        result = [item for item in data if isinstance(item, dict) and item]

        logger.info(f"Успешно прочитано {len(result)} транзакций из {file_path}")
        logger.debug(f"Первые 3 транзакции: {result[:3]}")

        return result

    except json.JSONDecodeError as e:
        logger.error(f"Ошибка парсинга JSON в файле {file_path}: {e}")
        return []
    except OSError as e:
        logger.error(f"Ошибка при чтении файла {file_path}: {e}")
        return []
    except Exception as e:
        logger.error(f"Неожиданная ошибка при чтении файла {file_path}: {e}")
        return []
