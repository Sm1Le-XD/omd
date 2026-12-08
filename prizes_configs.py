"""configure processing for nobel prizes"""

from collections.abc import Callable
from typing import Any

from json_dict_processing import Config, Record, create_processor


def process_award_year(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value if value > 0 else None
    if isinstance(value, str) and value.isdigit() and int(value) > 0:
        return int(value)
    return None


CONFIG_PRIZE: Config = {
    'prize_amount': ['prizeAmount'],
    'prize_amount_adjusted': ['prizeAmountAdjusted'],
    'award_year': (['awardYear'], process_award_year),
    'category_en': ['category', 'en'],
    'prize_status': ['prizeStatus'],
    'motivation': ['motivation', 'en'],
}


def prize_processor() -> Callable[[list[Record] | None], list[Record]]:
    return create_processor(CONFIG_PRIZE, list_processor=True)
