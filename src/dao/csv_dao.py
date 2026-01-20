# -*- coding: ascii -*-
from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path
from typing import List

from src.models.draw import Draw
from src.utils.validators import validate_draw


REQUIRED_COLUMNS = [
    "draw_id",
    "date",
    "front1",
    "front2",
    "front3",
    "front4",
    "front5",
    "back1",
    "back2",
]


def load_draws_from_csv(path: Path) -> List[Draw]:
    draws: List[Draw] = []
    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        missing = [c for c in REQUIRED_COLUMNS if c not in header]
        if missing:
            raise ValueError(f"CSV missing columns: {missing}")
        for row in reader:
            draw_id = row["draw_id"].strip()
            draw_date = dt.date.fromisoformat(row["date"].strip())
            front = [int(row[f"front{i}"]) for i in range(1, 6)]
            back = [int(row[f"back{i}"]) for i in range(1, 3)]
            validate_draw(front, back)
            draws.append(Draw(draw_id=draw_id, draw_date=draw_date, front=front, back=back))
    return draws
