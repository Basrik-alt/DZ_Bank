"""
Тесты для модуля external_api.
"""

from unittest.mock import Mock, patch

import pytest

from src.external_api import convert_to_rubles, get_currency_rate


def test_get_currency_rate_success():
    """Тест успешного получения курса валюты."""
    mock_response = Mock()
    mock_response.json.return_value = {
        "success": True,
        "rates": {"RUB": 92.45}
    }
    mock_response.status_code = 200

    with patch('requests.get', return_value=mock_response):
        with patch('os.getenv', return_value='test_api_key'):
            rate = get_currency_rate('USD')

    assert rate == 92.45


def test_get_currency_rate_api_error():
    """Тест ошибки API."""
    mock_response = Mock()
    mock_response.json.return_value = {
        "success": False,
        "error": "Invalid API key"
    }
    mock_response.status_code = 401

    with patch('requests.get', return_value=mock_response):
        with patch('os.getenv', return_value='test_api_key'):
            with pytest.raises(ValueError, match="Ошибка API"):
                get_currency_rate('USD')


def test_convert_to_rubles_rub():
    """Тест конвертации рублевой транзакции."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "RUB"}
        }
    }

    result = convert_to_rubles(transaction)
    assert result == 100.00


def test_convert_to_rubles_usd():
    """Тест конвертации USD транзакции."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"}
        }
    }

    with patch('src.external_api.get_currency_rate', return_value=92.45):
        result = convert_to_rubles(transaction)

    assert result == 9245.00


def test_convert_to_rubles_eur():
    """Тест конвертации EUR транзакции."""
    transaction = {
        "operationAmount": {
            "amount": "50.00",
            "currency": {"code": "EUR"}
        }
    }

    with patch('src.external_api.get_currency_rate', return_value=101.25):
        result = convert_to_rubles(transaction)

    assert result == 5062.50


def test_convert_to_rubles_missing_operation_amount():
    """Тест транзакции без operationAmount."""
    transaction = {}

    result = convert_to_rubles(transaction)
    assert result == 0.0


def test_convert_to_rubles_invalid_amount():
    """Тест транзакции с некорректной суммой."""
    transaction = {
        "operationAmount": {
            "amount": "invalid",
            "currency": {"code": "RUB"}
        }
    }

    result = convert_to_rubles(transaction)
    assert result == 0.0


def test_convert_to_rubles_api_connection_error():
    """Тест ошибки соединения с API."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"}
        }
    }

    with patch('src.external_api.get_currency_rate', side_effect=ConnectionError("API недоступен")):
        result = convert_to_rubles(transaction)

    assert result == 0.0


def test_convert_to_rubles_api_value_error():
    """Тест ошибки API (ValueError)."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"}
        }
    }

    with patch('src.external_api.get_currency_rate', side_effect=ValueError("Ошибка API")):
        result = convert_to_rubles(transaction)

    assert result == 0.0


def test_convert_to_rubles_unsupported_currency():
    """Тест конвертации неподдерживаемой валюты."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "GBP"}
        }
    }

    result = convert_to_rubles(transaction)
    assert result == 0.0


def test_convert_to_rubles_missing_currency_code():
    """Тест транзакции без кода валюты."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {}
        }
    }

    result = convert_to_rubles(transaction)
    assert result == 0.0


def test_convert_to_rubles_empty_currency():
    """Тест транзакции с пустым объектом currency."""
    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": None
        }
    }

    result = convert_to_rubles(transaction)
    assert result == 0.0