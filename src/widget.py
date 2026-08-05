from datetime import datetime
import re

# Импортируем строго те функции, которые требуют преподаватели.
# Это важно для проверки!
from .masks import get_mask_card_number, get_mask_account


def mask_account_card(account_card_str: str) -> str | None:
    """
    Маскирует банковскую карту, оставляя первые 4 цифры, звёздочки и последние 4.

    Args:
        account_card_str: Входная строка, содержащая тип карты и её номер.
            Например: `"Visa Platinum 7000792289606361"`.

    Returns:
        Маска вида `<тип> <маскированный_номер>` или None, если номер не найден.

    Примечание:
        Используется регулярное выражение для поиска номера длиной от 12 до 19 цифр.
    """

    # Разделяем строку по первому пробелу.
    # Получим список вида ["Тип", "Всё остальное"].
    parts = account_card_str.split(sep=" ", maxsplit=1)

    # Если нет хотя бы одного пробела или вторая часть пустая — ошибка.
    if len(parts) < 2 or not parts[1]:
        return None

    type_, number_part = parts[0].strip(), parts[1].strip()

    # Ищем первое длинное число в правой части строки.
    match = re.search(r"\d{4,19}", number_part)

    # Если число найдено...
    if match is not None:
        # Извлекаем его целиком.
        number = match.group()

        # Берём всё, что было слева от этого числа,
        # включая слова вроде "Platinum".
        left_part = number_part[:match.start()]

        # Собираем полный тип
        full_type = f"{type_} {left_part.strip()}"

        # Применяем нужную функцию-маску.
        masked_value = (
            get_mask_card_number(number) if len(number) == 16 else
            get_mask_account(number) if len(number) >= 4 else
            None
        )

        # Возвращаем результат с сохранением пробела перед маской.
        return f"{full_type} {masked_value}" if masked_value is not None else None

    # Если число не найдено, возвращаем ошибку.
    return None


def get_date(iso_string: str) -> str | None:
    """
        Преобразует строку даты в формате ISO8601 в формат DD.MM.ГГГГ.

        Args:
            iso_string: Дата в виде строки, например: "2019-07-03T18:35:29.512364".

        Returns:
            Дата в формате "ДД.ММ.ГГГГ", либо None при некорректном вводе.
        """
    try:
        dt = datetime.fromisoformat(iso_string)
        return dt.strftime("%d.%m.%Y")
    except ValueError:
        return None
