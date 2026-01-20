# -*- coding: ascii -*-
from __future__ import annotations

from typing import Iterable


FRONT_RANGE = range(1, 36)  # 1-35
BACK_RANGE = range(1, 13)   # 1-12


def validate_draw(front: Iterable[int], back: Iterable[int]) -> None:
    front_list = list(front)
    back_list = list(back)
    if len(front_list) != 5 or len(back_list) != 2:
        raise ValueError("Each draw must have 5 front and 2 back numbers.")
    if len(set(front_list)) != 5 or len(set(back_list)) != 2:
        raise ValueError("Duplicate numbers in a draw.")
    if not all(n in FRONT_RANGE for n in front_list):
        raise ValueError("Front numbers out of range 1-35.")
    if not all(n in BACK_RANGE for n in back_list):
        raise ValueError("Back numbers out of range 1-12.")
