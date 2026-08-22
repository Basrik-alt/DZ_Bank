"""
Модуль для настройки логирования в проекте.
"""

import logging
from pathlib import Path


def setup_logger(
    name: str, log_file: str, level: int = logging.DEBUG
) -> logging.Logger:
    """
    Настраивает и возвращает логгер с записью в файл.

    Аргументы:
        name (str): Имя логгера (обычно __name__).
        log_file (str): Имя файла для логов (например, 'masks.log').
        level (int): Уровень логирования (по умолчанию DEBUG).

    Возвращает:
        logging.Logger: Настроенный логгер.
    """
    # Создаем папку logs, если её нет
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    # Создаем логгер
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Если у логгера уже есть хендлеры - не добавляем новые
    if logger.handlers:
        return logger

    # Создаем файловый хендлер (перезаписываем при каждом запуске)
    log_path = log_dir / log_file
    file_handler = logging.FileHandler(log_path, mode="w", encoding="utf-8")
    file_handler.setLevel(level)

    # Создаем форматтер
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler.setFormatter(formatter)

    # Добавляем хендлер к логгеру
    logger.addHandler(file_handler)

    return logger
