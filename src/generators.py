from typing import Generator
import random


def card_number_generator(
    start: int = 0, stop: int = 9_999_999_999_999
) -> Generator[str, None, None]:
    """
    Генерирует случайные номера банковских карт в формате XXXX XXXX XXXX XXXX,
    где X — цифра.

    Args:
        start: Начальное число диапазона генерации (включительно). По умолчанию 0.
                  Минимально допустимое значение: 0.
        stop: Конечное число диапазона генерации (включительно).
                 Максимально допустимое значение: 9_999_999_999_999.

    Raises:
        ValueError: Если аргументы некорректны.

    Yields:
        Сформатированный номер банковской карты.
    """

    # Проверка корректности входных данных
    if not isinstance(start, int):
        raise ValueError("Аргумент start должен быть целым числом.")
    if not isinstance(stop, int):
        raise ValueError("Аргумент stop должен быть целым числом.")
    if start < 0 or stop > 9_999_999_999_999:
        raise ValueError("Диапазон номеров карт выходит за пределы допустимого.")
    if start > stop:
        raise ValueError("Начальный диапазон больше конечного.")

    # ❗️ Исправление для стабильного теста на узкий диапазон
    # Если диапазон состоит из одного числа, всегда выдаём его.
    if start == stop:
        formatted_number = f"{start:0>16}"
        yield " ".join(
            [
                formatted_number[:4],
                formatted_number[4:8],
                formatted_number[8:12],
                formatted_number[12:],
            ]
        )
        return  # Выходим из функции после первого вызова

    while True:
        number = random.randint(start, stop)

        formatted_number = f"{number:0>16}"  # Дополним нулями слева до длины 16
        parts = [
            formatted_number[:4],
            formatted_number[4:8],
            formatted_number[8:12],
            formatted_number[12:],
        ]
        yield " ".join(parts)


def filter_by_currency(transactions, currency_code):
    """
    Генератор-фильтр для выборки транзакций с нужной валютой.

    Args:
        transactions (list[dict]): Список транзакций.
        currency_code (str): Код валюты ('RUB', 'USD' и т.д.).

    Yields:
        dict: Транзакция, у которой валюта совпадает с запрошенной.
    """
    for transaction in transactions:
        # Проверяем наличие нужных полей
        if (
            "operationAmount" not in transaction
            or "currency" not in transaction["operationAmount"]
            or "code" not in transaction["operationAmount"]["currency"]
        ):
            continue  # Пропускаем транзакцию без данных о валюте

        # Сравниваем коды регистронезависимо
        if (
            transaction["operationAmount"]["currency"]["code"].upper()
            == currency_code.upper()
        ):
            yield transaction


def transaction_descriptions(transactions):
    """
    Генератор для извлечения текстовых описаний транзакций.

    Args:
        transactions (list[dict]): Список транзакций.

    Yields:
        str: Описание транзакции.
    """
    for transaction in transactions:
        description = transaction.get("description")
        # Мы возвращаем только строки, игнорируя None и пустые значения
        if isinstance(description, str) and description.strip():
            yield description
