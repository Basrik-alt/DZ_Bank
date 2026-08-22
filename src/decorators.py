"""
Модуль содержит служебные декораторы.
Реализован декоратор @log(filename=None), который регистрирует детали выполнения функций.
"""

import logging
import sys
from functools import wraps
from typing import Callable, Optional


def log(filename: Optional[str] = None) -> Callable:
    """
    Логирует детали выполнения декорируемой функции.
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Создаём локальный логгер внутри обертки, чтобы он пересоздавался для каждого теста
            logger = logging.getLogger(f"{func.__name__}_{id(func)}")
            logger.handlers.clear()  # Очищаем старые хендлеры, чтобы не плодить дубли
            logger.setLevel(logging.INFO)

            # Настраиваем вывод
            if filename is not None:
                handler = logging.FileHandler(filename, mode="a", encoding="utf-8")
            else:
                handler = logging.StreamHandler(sys.stderr)  # Явно указываем stderr

            formatter = logging.Formatter("%(message)s")
            handler.setFormatter(formatter)
            logger.addHandler(handler)

            result = None
            try:
                result = func(*args, **kwargs)
                message = f"{func.__name__} ok"
            except Exception as e:
                inputs_str = ", ".join(map(repr, args))
                kwargs_str = (
                    "{" + ", ".join(f"{k}={v!r}" for k, v in kwargs.items()) + "}"
                )
                kwargs_str = kwargs_str or "{}"
                message = (
                    f"{func.__name__} error: {type(e).__name__}. "
                    f"Inputs: ({inputs_str}), {kwargs_str}"
                )
                raise
            finally:
                # Логируем и принудительно сбрасываем буфер, чтобы pytest успел всё прочитать
                logger.info(message)
                for h in logger.handlers:
                    h.flush()

            return result

        return wrapper

    return decorator
