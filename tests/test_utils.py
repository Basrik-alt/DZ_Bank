"""
Тесты для модуля utils.
"""

import json
from unittest.mock import mock_open, patch

from src.utils import read_operations_from_json


def test_read_operations_from_json_success():
    """Тест успешного чтения JSON-файла."""
    mock_data = [
        {"id": 1, "amount": "100.00"},
        {"id": 2, "amount": "200.00"}
    ]
    mock_json = json.dumps(mock_data)

    with patch('builtins.open', mock_open(read_data=mock_json)):
        with patch('pathlib.Path.exists', return_value=True):
            result = read_operations_from_json("data/operations.json")

    assert result == mock_data
    assert len(result) == 2


def test_read_operations_from_json_empty_file():
    """Тест чтения пустого файла."""
    with patch('builtins.open', mock_open(read_data='')):
        with patch('pathlib.Path.exists', return_value=True):
            result = read_operations_from_json("data/operations.json")

    assert result == []


def test_read_operations_from_json_not_list():
    """Тест чтения файла, содержащего не список."""
    mock_data = {"key": "value"}
    mock_json = json.dumps(mock_data)

    with patch('builtins.open', mock_open(read_data=mock_json)):
        with patch('pathlib.Path.exists', return_value=True):
            result = read_operations_from_json("data/operations.json")

    assert result == []


def test_read_operations_from_json_file_not_found():
    """Тест отсутствия файла."""
    with patch('pathlib.Path.exists', return_value=False):
        result = read_operations_from_json("data/operations.json")

    assert result == []


def test_read_operations_from_json_filter_empty_dicts():
    """Тест фильтрации пустых словарей."""
    mock_data = [
        {"id": 1, "amount": "100.00"},
        {},
        {"id": 2, "amount": "200.00"},
        {}
    ]
    mock_json = json.dumps(mock_data)

    with patch('builtins.open', mock_open(read_data=mock_json)):
        with patch('pathlib.Path.exists', return_value=True):
            result = read_operations_from_json("data/operations.json")

    expected = [
        {"id": 1, "amount": "100.00"},
        {"id": 2, "amount": "200.00"}
    ]
    assert result == expected
    assert len(result) == 2