# -*- coding: ascii -*-
from __future__ import annotations

import collections
import statistics
from typing import Dict, Iterable, List, Tuple

from src.models.draw import Draw


def compute_freq(draws: Iterable[Draw]) -> Tuple[collections.Counter, collections.Counter]:
    front_counter: collections.Counter = collections.Counter()
    back_counter: collections.Counter = collections.Counter()
    for d in draws:
        front_counter.update(d.front)
        back_counter.update(d.back)
    return front_counter, back_counter


def recent_trends(draws: List[Draw], window: int) -> Tuple[collections.Counter, collections.Counter]:
    recent = draws[-window:] if window > 0 else draws
    return compute_freq(recent)


def gap_stats(draws: List[Draw], scope: str) -> Dict[int, Dict[str, float]]:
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
    front_sums = [sum(d.front) for d in draws]
    back_sums = [sum(d.back) for d in draws]
    return {
        "front_sum_mean": statistics.mean(front_sums),
        "front_sum_std": statistics.pstdev(front_sums),
        "back_sum_mean": statistics.mean(back_sums),
        "back_sum_std": statistics.pstdev(back_sums),
    }


def odd_even_ratio(nums: Iterable[int]) -> Tuple[int, int]:
    odd = sum(1 for n in nums if n % 2 == 1)
    even = sum(1 for n in nums if n % 2 == 0)
    return odd, even


def odd_even_stats(draws: Iterable[Draw]) -> Dict[str, collections.Counter]:
    front_ratios = [odd_even_ratio(d.front) for d in draws]
    back_ratios = [odd_even_ratio(d.back) for d in draws]
    return {
        "front_odd_even": collections.Counter(front_ratios),
        "back_odd_even": collections.Counter(back_ratios),
    }


def combo_count(draws: Iterable[Draw]) -> Tuple[collections.Counter, collections.Counter]:
    front_combos = collections.Counter(tuple(sorted(d.front)) for d in draws)
    back_combos = collections.Counter(tuple(sorted(d.back)) for d in draws)
    return front_combos, back_combos


def format_top(counter: collections.Counter, top_n: int) -> List[Tuple[int, int]]:
    return counter.most_common(top_n)
