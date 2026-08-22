"""
Тесты для модуля search_operations.
"""

from src.search_operations import (
    count_transactions_by_categories,
    filter_transactions_by_description,
)


def test_filter_transactions_by_description_success():
    """Тест успешного поиска по описанию."""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "Открытие вклада"},
        {"description": "Перевод с карты на карту"},
        {"description": "Пополнение счета"},
    ]

    result = filter_transactions_by_description(transactions, "Перевод")

    assert len(result) == 2
    assert result[0]["description"] == "Перевод организации"
    assert result[1]["description"] == "Перевод с карты на карту"


def test_filter_transactions_by_description_case_insensitive():
    """Тест регистронезависимого поиска."""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "перевод с карты"},
        {"description": "ПЕРЕВОД со счета"},
    ]

    result = filter_transactions_by_description(transactions, "перевод")

    assert len(result) == 3


def test_filter_transactions_by_description_no_match():
    """Тест поиска без совпадений."""
    transactions = [
        {"description": "Открытие вклада"},
        {"description": "Пополнение счета"},
    ]

    result = filter_transactions_by_description(transactions, "Перевод")

    assert result == []


def test_filter_transactions_by_description_empty_list():
    """Тест поиска по пустому списку."""
    result = filter_transactions_by_description([], "Перевод")

    assert result == []


def test_filter_transactions_by_description_empty_search():
    """Тест поиска с пустой строкой."""
    transactions = [
        {"description": "Перевод организации"},
    ]

    result = filter_transactions_by_description(transactions, "")

    assert result == []


def test_filter_transactions_by_description_no_description():
    """Тест транзакции без описания."""
    transactions = [
        {"id": 1},
        {"description": "Перевод организации"},
    ]

    result = filter_transactions_by_description(transactions, "Перевод")

    assert len(result) == 1
    assert result[0]["description"] == "Перевод организации"


def test_count_transactions_by_categories_success():
    """Тест успешного подсчета категорий."""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "Открытие вклада"},
        {"description": "Перевод с карты на карту"},
        {"description": "Пополнение счета"},
    ]
    categories = ["Перевод", "Вклад", "Пополнение"]

    result = count_transactions_by_categories(transactions, categories)

    assert result == {"Перевод": 2, "Вклад": 1, "Пополнение": 1}


def test_count_transactions_by_categories_case_insensitive():
    """Тест регистронезависимого подсчета категорий."""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "перевод с карты"},
        {"description": "ПЕРЕВОД со счета"},
    ]
    categories = ["Перевод"]

    result = count_transactions_by_categories(transactions, categories)

    assert result == {"Перевод": 3}


def test_count_transactions_by_categories_no_matches():
    """Тест подсчета без совпадений."""
    transactions = [
        {"description": "Открытие вклада"},
        {"description": "Пополнение счета"},
    ]
    categories = ["Перевод"]

    result = count_transactions_by_categories(transactions, categories)

    assert result == {"Перевод": 0}


def test_count_transactions_by_categories_empty_list():
    """Тест подсчета по пустому списку транзакций."""
    categories = ["Перевод", "Вклад"]
    result = count_transactions_by_categories([], categories)

    assert result == {"Перевод": 0, "Вклад": 0}


def test_count_transactions_by_categories_empty_categories():
    """Тест подсчета с пустым списком категорий."""
    transactions = [
        {"description": "Перевод организации"},
    ]
    result = count_transactions_by_categories(transactions, [])

    assert result == {}


def test_count_transactions_by_categories_no_description():
    """Тест транзакции без описания."""
    transactions = [
        {"id": 1},
        {"description": "Перевод организации"},
    ]
    categories = ["Перевод"]

    result = count_transactions_by_categories(transactions, categories)

    assert result == {"Перевод": 1}
