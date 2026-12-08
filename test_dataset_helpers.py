from dataset_helpers import (
    apply_aggregations,
    filter_data,
    group_by_attributes,
    missing_values,
)
from json_dict_processing import Record

DATA: list[Record] = [
    {'country': 'USA', 'age': 25},
    {'country': 'UK', 'age': 30},
    {'country': 'USA', 'age': 25},
    {'country': 'UK'},
]


def test_filter() -> None:
    assert filter_data(DATA, lambda row: row['country'] == 'USA') == [
        DATA[0], DATA[2],
    ]
    assert filter_data([], lambda row: True) == []


def test_group_by() -> None:
    assert group_by_attributes(DATA, ['country', 'age']) == {
        ('USA', 25): [DATA[0], DATA[2]],
        ('UK', 30): [DATA[1]],
        ('UK', None): [DATA[3]],
    }
    assert group_by_attributes([], ['country']) == {}


def test_aggregations_and_missing() -> None:
    assert apply_aggregations(DATA, {'count': len}) == {'count': 4}
    assert missing_values(DATA) == {'age': 1, 'country': 0}
    assert missing_values([]) == {}
