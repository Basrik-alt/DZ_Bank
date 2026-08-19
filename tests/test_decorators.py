"""
Тесты для модуля src.decorators.
Обязательные проверки: консольный вывод, обработка ошибки и запись в файл.
"""
from src.decorators import log
import os


def test_log_success(capsys):
    """
    Проверка успешного выполнения функции (вывод в stderr).
    """
    @log()
    def add(a, b):
        return a + b

    result = add(2, 3)

    captured = capsys.readouterr() # Логгер пишет именно в stderr!

    assert "add ok" in captured.err, (
        "Декоратор должен записать сообщение об успехе"
    )
    assert not captured.out, "Сообщение не должно попадать в stdout"
    assert result == 5, "Функция должна вернуть правильный результат"


def test_log_error(capsys):
    """
    Проверка обработки исключения внутри декорируемой функции.
    """
    # Создаём фиктивную функцию, которая всегда бросает ValueError
    def raise_value_error():
        raise ValueError("Test error")

    decorated_func = log()(raise_value_error)

    try:
        decorated_func()  # Вызываем обёртку
    except Exception:
        pass  # Нам важно только то, что будет в логе

    captured = capsys.readouterr()

    # Обратите внимание: здесь мы проверяем наличие полной строки об ошибке
    assert (
        "raise_value_error error: ValueError." in captured.err
    ), "Декоратор должен записать информацию об ошибке"


def test_log_to_file(tmp_path, capsys):
    """
    Проверка записи в файл.
    Используем tmp_path от pytest, чтобы не захламлять проект.
    """
    file_path = tmp_path / "log.txt"

    @log(str(file_path))
    def multiply(a, b):
        return a * b

    result = multiply(6, 7)  # Функция сработала успешно

    # ИЗМЕНЕНИЕ 1: "Съедаем" вывод в stderr (декоратор пишет туда всегда, даже при наличии файла).
    # Если этого не сделать, pytest может посчитать, что тест "грязный".
    capsys.readouterr()

    # Проверяем содержимое файла целиком
    with open(file_path, encoding="utf-8") as f:
        file_content = f.read().rstrip()  # Убираем все символы конца строки

    assert file_content == "multiply ok", "В файл должно быть записано сообщение успеха"
    assert result == 42, "Функция должна вернуть правильный результат"