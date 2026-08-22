import pytest

from src.widget import get_date, mask_account_card


@pytest.fixture(scope="module")
def card_samples():
    """
    Фикстура возвращает набор строк с разными типами карт и номерами,
    включая валидные и некорректные варианты.
    """
    return {
        # Валидная карта (16 цифр) и длинный счёт (>= 20 цифр)
        "valid": ["Visa Platinum 7000792289606361", "Account 12345678901234567890"],
        # Сюда больше НЕ ПОПАДЁТ '1234', т.к. это валидный короткий счёт.
        "invalid": ["", None, "Just text without numbers"],
        # Только длинные счета, чтобы проверить маску через виджет.
        "long_account": ["Account 12345678901234567890"],
    }


# 📝 ВНИМАНИЕ! Вот здесь изменена проверка!
@pytest.mark.parametrize("sample_type", ["valid", "invalid", "long_account"])
def test_mask_account_card(card_samples, sample_type):
    """
    Тестирует функцию маскирования через модуль widget.
    Использует параметризацию и фикстуру для генерации данных.
    """
    for input_str in card_samples[sample_type]:
        result = mask_account_card(input_str)

        if sample_type == "valid":
            # Для корректных карт проверяем наличие масок.
            assert isinstance(
                result, str
            ), f"Валидная карта должна быть замаскирована: {input_str}"
            parts = result.split()
            assert len(parts) > 1 and any(
                "*" in part for part in parts
            ), f"Валидная карта должна быть замаскирована: {input_str}"

        elif sample_type == "long_account":
            # Длинный счёт должен вернуть НЕПУСТУЮ строку!
            # Проверка на то, что результат — это строка вида "<Тип> <Маска>"
            # Мы не привязываемся к конкретным цифрам, так как они зависят от входного номера.
            assert isinstance(result, str) and len(result.split()) > 1, (
                f"Счёт '{input_str}' не был успешно замаскирован."
                f"\nПолучено: {result}\nОжидалось: строка из двух слов"
            )

        else:
            # Все остальные должны возвращать None или исходную строку.
            assert (
                result is None or result == input_str
            ), f"Некорректная обработка строки: {input_str}"


@pytest.mark.parametrize(
    "iso_string, expected",
    [
        ("2019-07-03T18:35:29.512364", "03.07.2019"),
        ("2023-12-31T23:59:59+03:00", "31.12.2023"),
        # Некорректные форматы
        ("not a date", None),
        ("2023-13-01", None),  # Неверный месяц
        ("", None),
        (None, None),
    ],
)
def test_get_date(iso_string, expected):
    """Проверяет преобразование даты из ISO в DD.MM.ГГГГ."""
    result = get_date(iso_string)
    assert (
        result == expected
    ), f"Ошибка при обработке '{iso_string}'. Ожидалось: {expected}, получено: {result}"
