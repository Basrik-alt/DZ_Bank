from datetime import datetime

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card_str: str) -> str | None:
    parts = account_card_str.split(" ", maxsplit=1)

    if len(parts) != 2:
        return None

    type_, number = parts[0], parts[1]

    # Проверяем длину номера для выбора функции маскировки
    masked_value = (
        get_mask_card_number(number)
        if len(number) == 16
        else get_mask_account(number) if len(number) >= 4 else None
    )

    return f"{type_} {masked_value}" if masked_value is not None else None


def get_date(iso_string: str) -> str | None:
    try:
        dt = datetime.fromisoformat(iso_string)
        return dt.strftime("%d.%m.%Y")
    except ValueError:
        return None
