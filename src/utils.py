"""
Модуль с утилитами для работы с JSON-файлами.
"""

import json
from pathlib import Path
from typing import Any, Dict, List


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
            return []

        # Читаем и парсим JSON
        with open(path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        # Проверяем, что данные - это список
        if not isinstance(data, list):
            return []

        # Фильтруем пустые словари
        result = [item for item in data if isinstance(item, dict) and item]

        return result

    except (json.JSONDecodeError, OSError):
        # Если файл поврежден или другие ошибки чтения
        return []
