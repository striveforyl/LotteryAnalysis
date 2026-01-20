# -*- coding: ascii -*-
from __future__ import annotations

from dataclasses import dataclass
import datetime as dt
from typing import List


@dataclass(frozen=True)
class Draw:
    draw_id: str
    draw_date: dt.date
    front: List[int]
    back: List[int]
