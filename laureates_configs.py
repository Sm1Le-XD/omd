"""configure processing for laureates"""

from collections.abc import Callable
from typing import Any

from json_dict_processing import Config, Record, create_processor
from prizes_configs import prize_processor

_PRIZE_PROCESSOR = prize_processor()


def process_prizes(value: Any) -> list[Record]:
    return _PRIZE_PROCESSOR(value)


def process_year(year_string: Any) -> int | None:
    if not isinstance(year_string, str):
        return None
    parts = year_string.split('-')
    if len(parts) not in (1, 3):
        return None
    year = parts[0]
    if len(year) != 4 or not year.isdigit() or int(year) == 0:
        return None
    if len(parts) == 3 and any(
        len(part) != 2 or not part.isdigit() for part in parts[1:]
    ):
        return None
    return int(year)


CONFIG_PERSON: Config = {
    'id': ['id'],
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], process_prizes),
}

CONFIG_ORG: Config = {
    'id': ['id'],
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], process_prizes),
}


def person_processor() -> Callable[[Record], Record]:
    return create_processor(CONFIG_PERSON)


def org_processor() -> Callable[[Record], Record]:
    return create_processor(CONFIG_ORG)


process_persons = person_processor()
process_orgs = org_processor()
