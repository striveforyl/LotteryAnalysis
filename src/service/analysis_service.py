# -*- coding: utf-8 -*-
from __future__ import annotations

import collections
import statistics
from typing import Dict, Iterable, List, Tuple

from src.models.draw import Draw


def compute_freq(draws: Iterable[Draw]) -> Tuple[collections.Counter, collections.Counter]:
    """统计前区和后区号码的历史出现次数。"""
    front_counter: collections.Counter = collections.Counter()
    back_counter: collections.Counter = collections.Counter()
    for d in draws:
        front_counter.update(d.front)
        back_counter.update(d.back)
    return front_counter, back_counter


def recent_trends(draws: List[Draw], window: int) -> Tuple[collections.Counter, collections.Counter]:
    """统计最近 N 期的号码热度，N 小于等于 0 时取全部期次。"""
    recent = draws[-window:] if window > 0 else draws
    return compute_freq(recent)


def gap_stats(draws: List[Draw], scope: str) -> Dict[int, Dict[str, float]]:
    """统计号码历史开奖间隔。"""
    if scope not in {"front", "back"}:
        raise ValueError(f"不支持的分区类型: {scope}")

    last_seen = {}
    gaps = collections.defaultdict(list)
    for idx, d in enumerate(draws):
        nums = d.front if scope == "front" else d.back
        for n in nums:
            if n in last_seen:
                gaps[n].append(idx - last_seen[n])
            last_seen[n] = idx
    out: Dict[int, Dict[str, float]] = {}
    for n, g in gaps.items():
        if g:
            out[n] = {
                "avg_gap": statistics.mean(g),
                "max_gap": max(g),
                "min_gap": min(g),
                "count": len(g),
            }
    return out


def sum_stats(draws: Iterable[Draw]) -> Dict[str, float]:
    """统计前区和值、后区和值的均值和标准差。"""
    front_sums = [sum(d.front) for d in draws]
    back_sums = [sum(d.back) for d in draws]
    return {
        "front_sum_mean": statistics.mean(front_sums),
        "front_sum_std": statistics.pstdev(front_sums),
        "back_sum_mean": statistics.mean(back_sums),
        "back_sum_std": statistics.pstdev(back_sums),
    }


def odd_even_ratio(nums: Iterable[int]) -> Tuple[int, int]:
    """返回一组号码中的奇偶比。"""
    odd = sum(1 for n in nums if n % 2 == 1)
    even = sum(1 for n in nums if n % 2 == 0)
    return odd, even


def odd_even_stats(draws: Iterable[Draw]) -> Dict[str, collections.Counter]:
    """统计奇偶比分布。"""
    front_ratios = [odd_even_ratio(d.front) for d in draws]
    back_ratios = [odd_even_ratio(d.back) for d in draws]
    return {
        "front_odd_even": collections.Counter(front_ratios),
        "back_odd_even": collections.Counter(back_ratios),
    }


def combo_count(draws: Iterable[Draw]) -> Tuple[collections.Counter, collections.Counter]:
    """统计重复出现的完整号码组合。"""
    front_combos = collections.Counter(tuple(sorted(d.front)) for d in draws)
    back_combos = collections.Counter(tuple(sorted(d.back)) for d in draws)
    return front_combos, back_combos


def format_top(counter: collections.Counter, top_n: int) -> List[Tuple[int, int]]:
    """返回出现次数最高的前 N 项。"""
    return counter.most_common(top_n)


def current_omission(draws: List[Draw], scope: str) -> Dict[int, int]:
    """统计每个号码距离最近一次出现已间隔多少期。"""
    if scope not in {"front", "back"}:
        raise ValueError(f"不支持的分区类型: {scope}")

    max_num = 35 if scope == "front" else 12
    omitted = {n: len(draws) for n in range(1, max_num + 1)}
    for idx, draw in enumerate(reversed(draws)):
        nums = draw.front if scope == "front" else draw.back
        for n in nums:
            if omitted[n] == len(draws):
                omitted[n] = idx
    return omitted
