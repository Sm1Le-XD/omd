"""aggregate records without pandas or numpy"""

from statistics import mean, median
from typing import Any

from json_dict_processing import Record


def values(data: list[Record], attribute: str) -> list[Any]:
    return [row[attribute] for row in data if row.get(attribute) is not None]


def mean_value(data: list[Record], attribute: str) -> float | None:
    numbers = values(data, attribute)
    return mean(numbers) if numbers else None


def median_value(data: list[Record], attribute: str) -> float | None:
    numbers = values(data, attribute)
    return median(numbers) if numbers else None


def max_value(data: list[Record], attribute: str) -> Any:
    return max(values(data, attribute), default=None)


def count(data: list[Record]) -> int:
    return len(data)


def top_n(data: list[Record], attribute: str, n: int = 5) -> list[Record]:
    valid = [row for row in data if row.get(attribute) is not None]
    ordered = sorted(valid, key=lambda row: row[attribute], reverse=True)
    return ordered[:max(n, 0)]
