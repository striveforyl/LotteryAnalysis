# -*- coding: utf-8 -*-
from __future__ import annotations

import argparse
from pathlib import Path
from src.dao.csv_dao import load_draws
from src.service.analysis_service import (
    combo_count,
    compute_freq,
    current_omission,
    format_top,
    gap_stats,
    odd_even_stats,
    recent_trends,
    sum_stats,
)


def _default_data_file() -> Path:
    """优先从 data 目录自动选择一个可用的数据文件。"""
    data_dir = Path("data")
    for pattern in ("*.xlsx", "*.xlsm", "*.csv"):
        matches = sorted(data_dir.glob(pattern))
        if matches:
            return matches[0]
    raise FileNotFoundError("data 目录下未找到可用的历史数据文件。")


def main() -> None:
    """解析命令行参数并输出大乐透历史分析结果。"""
    parser = argparse.ArgumentParser(description="大乐透历史数据分析工具")
    parser.add_argument("data_path", nargs="?", type=Path, help="历史数据文件路径，支持 xlsx/csv")
    parser.add_argument("--top", type=int, default=10, help="展示前 N 个号码")
    parser.add_argument("--window", type=int, default=30, help="最近 N 期统计窗口")
    args = parser.parse_args()

    data_path = args.data_path or _default_data_file()
    draws = load_draws(data_path)
    if not draws:
        raise SystemExit("数据文件中没有可分析的开奖记录。")

    front_counter, back_counter = compute_freq(draws)
    front_recent, back_recent = recent_trends(draws, args.window)
    gaps_front = gap_stats(draws, "front")
    gaps_back = gap_stats(draws, "back")
    sums = sum_stats(draws)
    odd_even = odd_even_stats(draws)
    front_combos, back_combos = combo_count(draws)
    front_omission = current_omission(draws, "front")
    back_omission = current_omission(draws, "back")
    latest_draw = draws[-1]

    print(f"数据文件: {data_path}")
    print(f"总期数: {len(draws)}")
    print(
        f"最新一期: {latest_draw.draw_id} {latest_draw.draw_date} "
        f"前区 {latest_draw.front} 后区 {latest_draw.back}"
    )

    print("\n历史高频前区号码:", format_top(front_counter, args.top))
    print("历史高频后区号码:", format_top(back_counter, args.top))
    print(f"\n最近 {args.window} 期前区热号:", format_top(front_recent, args.top))
    print(f"最近 {args.window} 期后区热号:", format_top(back_recent, args.top))

    front_omit_top = sorted(front_omission.items(), key=lambda item: item[1], reverse=True)[: args.top]
    back_omit_top = sorted(back_omission.items(), key=lambda item: item[1], reverse=True)[: args.top]
    print(f"\n当前前区遗漏前 {args.top}:", front_omit_top)
    print(f"当前后区遗漏前 {args.top}:", back_omit_top)

    print("\n和值统计:")
    for k, v in sums.items():
        print(f"  {k}: {v:.2f}")

    print("\n前区奇偶比分布:")
    for k, v in odd_even["front_odd_even"].most_common():
        print(f"  {k}: {v}")
    print("后区奇偶比分布:")
    for k, v in odd_even["back_odd_even"].most_common():
        print(f"  {k}: {v}")

    print("\n前区历史最大间隔:")
    for n, stats in sorted(gaps_front.items(), key=lambda x: x[1]["max_gap"], reverse=True)[: args.top]:
        print(f"  {n}: {stats}")
    print("后区历史最大间隔:")
    for n, stats in sorted(gaps_back.items(), key=lambda x: x[1]["max_gap"], reverse=True)[: args.top]:
        print(f"  {n}: {stats}")

    print("\n重复出现最多的前区组合:")
    for combo, cnt in front_combos.most_common(5):
        print(f"  {combo}: {cnt}")
    print("重复出现最多的后区组合:")
    for combo, cnt in back_combos.most_common(5):
        print(f"  {combo}: {cnt}")


if __name__ == "__main__":
    main()
