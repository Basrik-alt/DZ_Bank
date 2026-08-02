# pyright: reportUnknownVariableType=false


def get_mask_card_number(card_number: str) -> str | None:
    """
    Маскировка номера банковской карты.
    Входная строка должна быть ровно 16 символов.
    Возвращает формат XXXX XX**** **** XXXX.
    """
    if len(card_number) != 16 or not card_number.isdigit():
        return None

    parts = [
        card_number[:4],  # Первые 4 символа
        card_number[4:6],  # Следующие 2 символа
        "*" * 4,  # Заменяем звездочками
        "*" * 4,
        card_number[-4:],  # Последние 4 символа
    ]
    return " ".join(parts)


def get_mask_account(account_number: str) -> str | None:
    """
    Маскировка номера банковского счета.
    Входная строка должна быть >= 4 символов.
    Возвращает формат **XXXX.
    """
    if len(account_number) < 4 or not account_number.isdigit():
        return None

    masked_part = "*" * (len(account_number) - 4)
    visible_part = account_number[-4:]
    return f"{masked_part}{visible_part}"
