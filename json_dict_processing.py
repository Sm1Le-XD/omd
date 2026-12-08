"""extract fields from json objects"""

from collections.abc import Callable, Mapping, Sequence
from typing import Any

Path = list[str]
Config = dict[str, Path | tuple[Path, Callable[[Any], Any]]]
Record = dict[str, Any]


def extract_nested_value(obj: Any, keys: Sequence[str]) -> Any:
    for key in keys:
        if not isinstance(obj, Mapping):
            return None
        obj = obj.get(key)
    return obj


def process_dictionary_with_config(
    dictionary: Record, config: Config
) -> Record:
    """transform configured values; missing paths are passed as None"""
    result: Record = {}
    for attribute, spec in config.items():
        if isinstance(spec, tuple):
            path, transform = spec
            value = extract_nested_value(dictionary, path)
            result[attribute] = transform(value)
        else:
            result[attribute] = extract_nested_value(dictionary, spec)
    return result


def process_list_of_dicts_with_config(
    list_of_dicts: list[Record] | None,
    config: Config
) -> list[Record]:
    return [
        process_dictionary_with_config(item, config)
        for item in (list_of_dicts or [])
    ]


def create_processor(
    config: Config, list_processor: bool = False
) -> Callable[[Any], Any]:
    if list_processor:
        return lambda obj: process_list_of_dicts_with_config(obj, config)
    return lambda obj: process_dictionary_with_config(obj, config)
