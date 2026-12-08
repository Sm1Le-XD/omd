"""add and remove attributes without mutating records"""

from collections.abc import Callable
from typing import Any

from json_dict_processing import Record


def add_attribute(
    data: list[Record], name: str, function: Callable[[Record], Any]
) -> list[Record]:
    return [{**record, name: function(record)} for record in data]


def remove_attribute(data: list[Record], name: str) -> list[Record]:
    return [
        {key: value for key, value in record.items() if key != name}
        for record in data
    ]
