# -*- coding: utf-8 -*-
from __future__ import annotations

from dataclasses import dataclass
import datetime as dt
from typing import List


@dataclass(frozen=True)
class Draw:
    """表示一条标准化后的大乐透开奖记录。"""
    draw_id: str
    draw_date: dt.date
    front: List[int]
    back: List[int]
