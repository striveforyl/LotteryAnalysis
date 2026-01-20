# -*- coding: utf-8 -*-
from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path
from typing import List

from openpyxl import load_workbook

from src.models.draw import Draw
from src.utils.validators import validate_draw


CSV_REQUIRED_COLUMNS = [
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

EXCEL_REQUIRED_COLUMNS = [
    "期号",
    "开奖日期",
    "前区1",
    "前区2",
    "前区3",
    "前区4",
    "前区5",
    "后区1",
    "后区2",
]

def _sort_draws(draws: List[Draw]) -> List[Draw]:
    """按开奖日期和期号升序排序，确保时间序列分析稳定。"""
    draws.sort(key=lambda d: (d.draw_date, d.draw_id))
    return draws


def load_draws(path: Path) -> List[Draw]:
    """根据文件扩展名读取历史数据，支持 CSV 和 Excel。"""
    if not path.exists():
        raise FileNotFoundError(f"数据文件不存在: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        return load_draws_from_csv(path)
    if suffix in {".xlsx", ".xlsm"}:
        return load_draws_from_excel(path)
    raise ValueError(f"不支持的文件格式: {path.suffix}")


def load_draws_from_csv(path: Path) -> List[Draw]:
    """从 CSV 文件读取开奖数据。"""
    draws: List[Draw] = []

    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        missing = [c for c in CSV_REQUIRED_COLUMNS if c not in header]
        if missing:
            raise ValueError(f"CSV 缺少字段: {missing}")

        for row_num, row in enumerate(reader, start=2):
            try:
                draw_id = row["draw_id"].strip()
                draw_date = dt.date.fromisoformat(row["date"].strip())
                front = [int(row[f"front{i}"]) for i in range(1, 6)]
                back = [int(row[f"back{i}"]) for i in range(1, 3)]
                validate_draw(front, back)
            except Exception as exc:
                raise ValueError(f"CSV 第 {row_num} 行数据不合法: {exc}") from exc

            draws.append(Draw(draw_id=draw_id, draw_date=draw_date, front=front, back=back))

    return _sort_draws(draws)


def load_draws_from_excel(path: Path) -> List[Draw]:
    """从 Excel 文件读取大乐透历史数据。"""
    workbook = load_workbook(path, read_only=True, data_only=True)
    sheet = workbook[workbook.sheetnames[0]]
    rows = sheet.iter_rows(values_only=True)
    header = next(rows, None)
    if header is None:
        return []

    header_list = [str(col).strip() if col is not None else "" for col in header]
    missing = [c for c in EXCEL_REQUIRED_COLUMNS if c not in header_list]
    if missing:
        raise ValueError(f"Excel 缺少字段: {missing}")

    col_index = {name: idx for idx, name in enumerate(header_list)}
    draws: List[Draw] = []
    for row_num, row in enumerate(rows, start=2):
        if row is None or all(cell is None for cell in row):
            continue

        try:
            draw_id = str(row[col_index["期号"]]).strip()
            raw_date = row[col_index["开奖日期"]]
            if isinstance(raw_date, dt.datetime):
                draw_date = raw_date.date()
            elif isinstance(raw_date, dt.date):
                draw_date = raw_date
            else:
                draw_date = dt.date.fromisoformat(str(raw_date).strip())

            front = [int(row[col_index[f"前区{i}"]]) for i in range(1, 6)]
            back = [int(row[col_index[f"后区{i}"]]) for i in range(1, 3)]
            validate_draw(front, back)
        except Exception as exc:
            raise ValueError(f"Excel 第 {row_num} 行数据不合法: {exc}") from exc

        draws.append(Draw(draw_id=draw_id, draw_date=draw_date, front=front, back=back))

    return _sort_draws(draws)
