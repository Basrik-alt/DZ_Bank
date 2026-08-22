"""
Тесты для модуля file_operations.
"""

from unittest.mock import Mock, patch

import pandas as pd
import pytest

from src.file_operations import read_transactions_from_csv, read_transactions_from_excel

# === Тесты для CSV ===


def test_read_transactions_from_csv_success():
    """Тест успешного чтения CSV-файла."""
    mock_data = [
        {"id": 1, "amount": "100.00", "currency": "USD"},
        {"id": 2, "amount": "200.00", "currency": "EUR"},
    ]
    mock_df = pd.DataFrame(mock_data)

    with patch("pandas.read_csv", return_value=mock_df):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_csv("data/transactions.csv")

    assert len(result) == 2
    assert result == mock_data


def test_read_transactions_from_csv_file_not_found():
    """Тест отсутствия CSV-файла."""
    with patch("pathlib.Path.exists", return_value=False):
        result = read_transactions_from_csv("data/not_found.csv")

    assert result == []


def test_read_transactions_from_csv_empty_file():
    """Тест чтения пустого CSV-файла."""
    mock_df = pd.DataFrame()

    with patch("pandas.read_csv", return_value=mock_df):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_csv("data/empty.csv")

    assert result == []


def test_read_transactions_from_csv_parser_error():
    """Тест ошибки парсинга CSV."""
    with patch("pandas.read_csv", side_effect=pd.errors.ParserError("Ошибка парсинга")):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_csv("data/invalid.csv")

    assert result == []


def test_read_transactions_from_csv_empty_data_error():
    """Тест ошибки пустых данных в CSV."""
    with patch("pandas.read_csv", side_effect=pd.errors.EmptyDataError("Нет данных")):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_csv("data/empty.csv")

    assert result == []


# === Тесты для Excel ===


def test_read_transactions_from_excel_success():
    """Тест успешного чтения Excel-файла."""
    mock_data = [
        {"id": 1, "amount": "100.00", "currency": "USD"},
        {"id": 2, "amount": "200.00", "currency": "EUR"},
    ]
    mock_df = pd.DataFrame(mock_data)

    with patch("pandas.read_excel", return_value=mock_df):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_excel("data/transactions_excel.xlsx")

    assert len(result) == 2
    assert result == mock_data


def test_read_transactions_from_excel_file_not_found():
    """Тест отсутствия Excel-файла."""
    with patch("pathlib.Path.exists", return_value=False):
        result = read_transactions_from_excel("data/not_found.xlsx")

    assert result == []


def test_read_transactions_from_excel_empty_file():
    """Тест чтения пустого Excel-файла."""
    mock_df = pd.DataFrame()

    with patch("pandas.read_excel", return_value=mock_df):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_excel("data/empty.xlsx")

    assert result == []


def test_read_transactions_from_excel_value_error():
    """Тест ошибки чтения Excel (ValueError)."""
    with patch("pandas.read_excel", side_effect=ValueError("Ошибка чтения Excel")):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_excel("data/invalid.xlsx")

    assert result == []


def test_read_transactions_from_excel_general_exception():
    """Тест общей ошибки при чтении Excel."""
    with patch("pandas.read_excel", side_effect=Exception("Неожиданная ошибка")):
        with patch("pathlib.Path.exists", return_value=True):
            result = read_transactions_from_excel("data/invalid.xlsx")

    assert result == []
