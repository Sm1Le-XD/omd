"""work with lists of dictionaries"""

from collections import defaultdict
from collections.abc import Callable, Sequence
from typing import Any

from json_dict_processing import Record


def filter_data(
    data: list[Record], condition: Callable[[Record], bool]
) -> list[Record]:
    return [record for record in data if condition(record)]


def group_by_attributes(
    data: list[Record], attributes: Sequence[str]
) -> dict[tuple[Any, ...], list[Record]]:
    groups: dict[tuple[Any, ...], list[Record]] = defaultdict(list)
    for record in data:
        key = tuple(record.get(attribute) for attribute in attributes)
        groups[key].append(record)
    return dict(groups)


def apply_aggregations(
    data: list[Record], aggregations: dict[str, Callable[[list[Record]], Any]]
) -> Record:
    return {name: function(data) for name, function in aggregations.items()}


def missing_values(data: list[Record]) -> dict[str, int]:
    fields = sorted({field for record in data for field in record})
    return {
        field: sum(record.get(field) is None for record in data)
        for field in fields
    }
