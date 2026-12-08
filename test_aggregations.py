from aggregations import count, max_value, mean_value, median_value, top_n
from json_dict_processing import Record

DATA: list[Record] = [{'x': 0}, {'x': 2}, {'x': 10}, {}, {'x': None}]


def test_numeric_aggregations() -> None:
    assert mean_value(DATA, 'x') == 4
    assert median_value(DATA, 'x') == 2
    assert max_value(DATA, 'x') == 10
    assert count(DATA) == 5
    assert median_value([{'x': 2}, {'x': 4}], 'x') == 3


def test_empty() -> None:
    assert mean_value([], 'x') is None
    assert median_value([{}], 'x') is None
    assert max_value([], 'x') is None
    assert count([]) == 0


def test_top_n() -> None:
    assert top_n(DATA, 'x', 2) == [{'x': 10}, {'x': 2}]
    assert top_n(DATA, 'x', 0) == []
    assert top_n(DATA, 'x', -1) == []
