"""
Главный модуль проекта с пользовательским интерфейсом.
"""

import sys
from typing import Any, Dict, List

from src.external_api import convert_to_rubles
from src.file_operations import (
    read_transactions_from_csv,
    read_transactions_from_excel,
)
from src.masks import get_mask_account, get_mask_card_number
from src.search_operations import (
    filter_transactions_by_description,
)
from src.utils import read_operations_from_json

# Возможные статусы транзакций
VALID_STATUSES = ["EXECUTED", "CANCELED", "PENDING"]


def get_user_input(prompt: str, default: str = None) -> str:
    """
    Получает ввод от пользователя с учетом регистра.

    Аргументы:
        prompt (str): Текст приглашения.
        default (str, optional): Значение по умолчанию.

    Возвращает:
        str: Введенная пользователем строка.
    """
    if default:
        full_prompt = f"{prompt} ({default}): "
    else:
        full_prompt = f"{prompt}: "

    user_input = input(full_prompt).strip()

    if not user_input and default:
        return default

    return user_input


def select_file() -> Dict[str, Any]:
    """
    Позволяет пользователю выбрать файл с транзакциями.

    Возвращает:
        Dict[str, Any]: Словарь с выбранным файлом и данными.
    """
    print("\nПривет! Добро пожаловать в программу работы с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")

    while True:
        choice = get_user_input("Введите номер пункта")

        if choice == "1":
            print("Для обработки выбран JSON-файл.")
            return {"type": "json", "path": "data/operations.json"}
        elif choice == "2":
            print("Для обработки выбран CSV-файл.")
            return {"type": "csv", "path": "data/transactions.csv"}
        elif choice == "3":
            print("Для обработки выбран XLSX-файл.")
            return {"type": "xlsx", "path": "data/transactions_excel.xlsx"}
        else:
            print("Неверный ввод. Пожалуйста, выберите 1, 2 или 3.")


def read_transactions(file_info: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Читает транзакции из выбранного файла.

    Аргументы:
        file_info (Dict[str, Any]): Информация о файле.

    Возвращает:
        List[Dict[str, Any]]: Список транзакций.
    """
    file_type = file_info["type"]
    file_path = file_info["path"]

    if file_type == "json":
        return read_operations_from_json(file_path)
    elif file_type == "csv":
        return read_transactions_from_csv(file_path)
    elif file_type == "xlsx":
        return read_transactions_from_excel(file_path)
    else:
        return []


def filter_by_status(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует транзакции по статусу.

    Аргументы:
        transactions (List[Dict[str, Any]]): Список транзакций.

    Возвращает:
        List[Dict[str, Any]]: Отфильтрованный список.
    """
    while True:
        print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
        print("Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING")

        status = get_user_input("Введите статус").upper()

        if status in VALID_STATUSES:
            filtered = [t for t in transactions if t.get("state", "").upper() == status]
            print(f"Операции отфильтрованы по статусу '{status}'")
            return filtered
        else:
            print(f'Статус операции "{status}" недоступен.')


def filter_by_date(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Сортирует транзакции по дате (по запросу пользователя).

    Аргументы:
        transactions (List[Dict[str, Any]]): Список транзакций.

    Возвращает:
        List[Dict[str, Any]]: Отсортированный список.
    """
    answer = get_user_input("Отсортировать операции по дате? (да/нет)", "нет")

    if answer.lower() == "да":
        while True:
            order = get_user_input(
                "Отсортировать по возрастанию или по убыванию?", "по убыванию"
            )
            if order.lower() in ["по возрастанию", "возрастанию", "возрастание"]:
                return sorted(
                    transactions, key=lambda x: x.get("date", ""), reverse=False
                )
            elif order.lower() in ["по убыванию", "убыванию", "убывание"]:
                return sorted(
                    transactions, key=lambda x: x.get("date", ""), reverse=True
                )
            else:
                print("Неверный ввод. Введите 'по возрастанию' или 'по убыванию'.")
    else:
        return transactions


def filter_by_currency(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует транзакции по валюте (только рублевые).

    Аргументы:
        transactions (List[Dict[str, Any]]): Список транзакций.

    Возвращает:
        List[Dict[str, Any]]: Отфильтрованный список.
    """
    answer = get_user_input("Выводить только рублевые транзакции? (да/нет)", "нет")

    if answer.lower() == "да":
        return [
            t
            for t in transactions
            if t.get("operationAmount", {}).get("currency", {}).get("code") == "RUB"
        ]
    else:
        return transactions


def filter_by_description(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует транзакции по описанию (по запросу пользователя).

    Аргументы:
        transactions (List[Dict[str, Any]]): Список транзакций.

    Возвращает:
        List[Dict[str, Any]]: Отфильтрованный список.
    """
    answer = get_user_input(
        "Отфильтровать список транзакций по определенному слову в описании? (да/нет)",
        "нет",
    )

    if answer.lower() == "да":
        search_string = get_user_input("Введите слово для поиска")
        return filter_transactions_by_description(transactions, search_string)
    else:
        return transactions


def format_transaction(transaction: Dict[str, Any]) -> str:
    """
    Форматирует одну транзакцию для вывода в консоль.

    Аргументы:
        transaction (Dict[str, Any]): Транзакция.

    Возвращает:
        str: Отформатированная строка.
    """
    date = transaction.get("date", "")
    if date:
        date = date[:10].replace("-", ".")[::-1]  # Форматируем дату

    description = transaction.get("description", "Без описания")

    # Форматируем отправителя и получателя
    from_account = transaction.get("from", "")
    to_account = transaction.get("to", "")

    if from_account:
        # Определяем, карта это или счет
        if from_account.startswith("Счет"):
            from_account = get_mask_account(from_account)
        else:
            from_account = get_mask_card_number(from_account)

    if to_account:
        if to_account.startswith("Счет"):
            to_account = get_mask_account(to_account)
        else:
            to_account = get_mask_card_number(to_account)

    # Получаем сумму и валюту
    amount_data = transaction.get("operationAmount", {})
    amount = amount_data.get("amount", "0")
    currency = amount_data.get("currency", {}).get("code", "RUB")
    amount_in_rub = convert_to_rubles(transaction)

    if currency == "RUB":
        amount_str = f"{amount} руб."
    else:
        amount_str = f"{amount} {currency}"

    # Формируем строку с переводом
    if from_account and to_account:
        transfer_str = f"{from_account} -> {to_account}"
    else:
        transfer_str = ""

    result = f"{date} {description}\n"
    if transfer_str:
        result += f"{transfer_str}\n"
    result += f"Сумма: {amount_str}"

    # Если валюта не рубль, показываем конвертированную сумму
    if currency != "RUB" and amount_in_rub > 0:
        result += f" (≈ {amount_in_rub:.2f} руб.)"

    return result


def print_transactions(transactions: List[Dict[str, Any]]) -> None:
    """
    Выводит список транзакций в консоль.

    Аргументы:
        transactions (List[Dict[str, Any]]): Список транзакций.
    """
    if not transactions:
        print(
            "\nНе найдено ни одной транзакции, подходящей под ваши условия фильтрации"
        )
        return

    print(f"\nВсего банковских операций в выборке: {len(transactions)}")
    print()

    for transaction in transactions:
        print(format_transaction(transaction))
        print()


def main() -> None:
    """Главная функция программы."""
    try:
        # 1. Выбор файла
        file_info = select_file()

        # 2. Чтение транзакций
        transactions = read_transactions(file_info)

        if not transactions:
            print("Не удалось загрузить транзакции. Проверьте файл.")
            return

        # 3. Фильтрация по статусу
        transactions = filter_by_status(transactions)

        if not transactions:
            print("Не найдено ни одной транзакции с выбранным статусом")
            return

        # 4. Сортировка по дате
        transactions = filter_by_date(transactions)

        # 5. Фильтрация по валюте
        transactions = filter_by_currency(transactions)

        # 6. Фильтрация по описанию
        transactions = filter_by_description(transactions)

        # 7. Вывод результатов
        print_transactions(transactions)

    except KeyboardInterrupt:
        print("\nПрограмма завершена пользователем.")
        sys.exit(0)
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
