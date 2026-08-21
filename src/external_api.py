"""
Модуль для работы с внешними API.
"""

import os
from typing import Any, Dict

import requests
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()


def get_currency_rate(currency_code: str) -> float:
    """
    Получает курс валюты к рублю через Exchange Rates Data API.

    Аргументы:
        currency_code (str): Код валюты (например, 'USD' или 'EUR').

    Возвращает:
        float: Курс валюты к рублю.

    Пример:
        >>> get_currency_rate('USD')
        92.45
    """
    api_key = os.getenv('EXCHANGE_RATES_API_KEY')
    if not api_key:
        raise ValueError(
            "API ключ не найден. Укажите EXCHANGE_RATES_API_KEY в .env файле"
        )

    url = "https://api.apilayer.com/exchangerates_data/latest"
    headers = {"apikey": api_key}
    params = {"base": currency_code, "symbols": "RUB"}

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get('success'):
            return data['rates']['RUB']
        else:
            raise ValueError(
                f"Ошибка API: {data.get('error', 'Неизвестная ошибка')}"
            )

    except requests.exceptions.RequestException as e:
        raise ConnectionError(f"Ошибка при обращении к API: {e}")


def convert_to_rubles(transaction: Dict[str, Any]) -> float:
    """
    Конвертирует сумму транзакции в рубли.

    Аргументы:
        transaction (Dict[str, Any]): Словарь с данными о транзакции.
                                     Должен содержать operationAmount с amount
                                     и currency.

    Возвращает:
        float: Сумма транзакции в рублях.

    Пример:
        >>> transaction = {
        ...     "operationAmount": {
        ...         "amount": "100.00",
        ...         "currency": {"code": "USD"}
        ...     }
        ... }
        >>> convert_to_rubles(transaction)
        9245.0
    """
    try:
        operation_amount = transaction.get('operationAmount', {})
        if not operation_amount:
            return 0.0

        amount_str = operation_amount.get('amount', '0')
        amount = float(amount_str)

        currency = operation_amount.get('currency', {})

        # Проверка: если currency это None или пустой словарь
        if currency is None:
            return 0.0
        if not currency:
            return 0.0

        currency_code = currency.get('code')

        # Если код валюты отсутствует
        if not currency_code:
            return 0.0

        # Если валюта уже рубли, возвращаем сумму как есть
        if currency_code == 'RUB':
            return amount

        # Для USD и EUR конвертируем через API
        if currency_code in ['USD', 'EUR']:
            try:
                rate = get_currency_rate(currency_code)
                return amount * rate
            except (ConnectionError, ValueError):
                # Если API недоступен или ошибка, возвращаем 0
                return 0.0

        # Для других валют возвращаем 0
        return 0.0

    except (ValueError, TypeError, KeyError):
        return 0.0
