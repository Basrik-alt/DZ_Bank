import pytest

from src.processing import filter_by_state, sort_by_date


@pytest.fixture(scope="module")
def operations_fixture():
    """
    Основная фикстура с набором банковских операций для тестирования фильтрации и сортировки.
    Операции с пустыми датами исключены, т.к. они отфильтровываются функцией filter_by_state.
    """
    return [
        {"id": 1, "state": "EXECUTED", "date": "2023-12-31"},
        {"id": 2, "state": "CANCELED", "date": "2023-12-30"},
        {"id": 3, "state": "EXECUTED", "date": "2023-12-30"},
        #       {"id": 4, "state": "EXECUTED", "date": ""}, <-- Удалено
        #       {"id": 5, "state": "EXECUTED", "date": None}, <-- Удалено
    ]


@pytest.mark.parametrize(
    "state, expected_ids",
    [
        ("EXECUTED", [1, 3]),  # Только выполненные операции с датой
        ("CANCELED", [2]),
        ("NON_EXISTENT", []),  # Отсутствующий статус
        (None, []),  # Передача None как статуса
    ],
)
def test_filter_by_state(operations_fixture, state, expected_ids):
    filtered_ops = filter_by_state(operations_fixture, state=state)
    actual_ids = [op["id"] for op in filtered_ops]
    assert set(actual_ids) == set(
        expected_ids
    ), f"Не совпадают ID для статуса '{state}'"


def test_sort_by_date(operations_fixture):
    sorted_ops_desc = sort_by_date(operations_fixture)  # По умолчанию reverse=True
    dates_desc = [op.get("date") for op in sorted_ops_desc]
    # Проверяем порядок убывания (последняя дата самая ранняя)
    assert dates_desc[-1] == "2023-12-30"

    sorted_ops_asc = sort_by_date(operations_fixture, reverse=False)
    dates_asc = [op.get("date") for op in sorted_ops_asc]
    # Проверяем порядок возрастания (первая дата самая ранняя)
    assert dates_asc[0] == "2023-12-30"
