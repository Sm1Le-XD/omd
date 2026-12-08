from atribute_manager import add_attribute, remove_attribute
from json_dict_processing import Record


def test_add_attribute() -> None:
    data: list[Record] = [{'x': 3}]
    assert add_attribute(data, 'y', lambda row: row['x'] * 2) == [
        {'x': 3, 'y': 6},
    ]
    assert data == [{'x': 3}]
    assert add_attribute([], 'y', lambda row: 1) == []


def test_remove_attribute() -> None:
    data: list[Record] = [{'x': 3, 'y': 6}, {'x': 2}]
    assert remove_attribute(data, 'y') == [{'x': 3}, {'x': 2}]
    assert data[0]['y'] == 6
