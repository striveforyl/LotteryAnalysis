# -*- coding: utf-8 -*-
from __future__ import annotations

from typing import Iterable


FRONT_RANGE = range(1, 36)  # 1-35
BACK_RANGE = range(1, 13)   # 1-12


def validate_draw(front: Iterable[int], back: Iterable[int]) -> None:
    """校验一期开奖结果是否满足大乐透规则。"""
    front_list = list(front)
    back_list = list(back)
    if len(front_list) != 5 or len(back_list) != 2:
        raise ValueError("每期开奖结果必须包含 5 个前区号码和 2 个后区号码。")
    if len(set(front_list)) != 5 or len(set(back_list)) != 2:
        raise ValueError("同一期开奖结果中存在重复号码。")
    if not all(n in FRONT_RANGE for n in front_list):
        raise ValueError("前区号码必须在 1 到 35 之间。")
    if not all(n in BACK_RANGE for n in back_list):
        raise ValueError("后区号码必须在 1 到 12 之间。")
