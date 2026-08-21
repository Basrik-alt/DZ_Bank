"""
Модуль с функциями маскировки номеров карт и счетов.
"""

from src.logger_config import setup_logger

# Настраиваем логгер для модуля masks
logger = setup_logger('masks', 'masks.log')


def get_mask_card_number(card_number: str | None) -> str | None:
    """
    Маскирует банковскую карту по шаблону: первые 4 цифры, затем две звёздочки,
    далее два блока из четырёх звёздочек (разделены пробелом), последние 4 цифры.

    Args:
        card_number: Номер карты (строка). Например: "4142882937658947" или "4142 8829 3765 8947".

    Returns:
        Маска вида "<первые_4> ** **** **** <последние_4>" или None при ошибке.

    Примечание:
        Функция проверяет длину очищенного номера.
    """
    # Проверка на валидный входной тип данных.
    if not isinstance(card_number, str):
        logger.error(f"Некорректный тип данных: ожидалась строка, получен {type(card_number).__name__}")
        return None

    # Очищаем номер от любых нецифровых символов.
    clean_number = "".join(filter(str.isdigit, card_number))

    # Длина строго 16 цифр — это карта.
    if len(clean_number) == 16:
        parts = [
            clean_number[:4],          # Первые 4 цифры
            f"{clean_number[4:6]}**",  # Следующие 2 + **
            "****",                    # Группа из четырёх звёздочек (первая)
            "****",                    # Группа из четырёх звёздочек (вторая)
            clean_number[-4:],         # Последние 4 цифры
        ]
        result = " ".join(parts)
        logger.debug(f"Успешная маскировка карты: {card_number} -> {result}")
        return result

    logger.error(f"Некорректная длина номера карты: {len(clean_number)} (ожидается 16)")
    return None


def get_mask_account(account_number: str | None) -> str | None:
    """
    Маска для банковского счёта формата **XXXX.

    Длина входной строки должна быть >= 4 символов.
    """
    # Проверяем только наличие объекта и минимальную длину.
    if account_number is None:
        logger.error("Номер счета отсутствует (None)")
        return None

    if len(account_number) < 4:
        logger.error(f"Номер счета слишком короткий: {len(account_number)} символов (минимум 4)")
        return None

    # Возвращаем первые два символа как звёздочки.
    result = f"**{account_number[-4:]}"
    logger.debug(f"Успешная маскировка счета: {account_number} -> {result}")
    return result
