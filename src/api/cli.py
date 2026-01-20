# -*- coding: ascii -*-
from __future__ import annotations

import argparse
from pathlib import Path
#测试
from src.dao.csv_dao import load_draws_from_csv
from src.service.analysis_service import (
    combo_count,
    compute_freq,
    format_top,
    gap_stats,
    odd_even_stats,
    recent_trends,
    sum_stats,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="DLT (Super Lotto) analysis tool")
    parser.add_argument("csv_path", type=Path, help="CSV file path with draw history")
    parser.add_argument("--top", type=int, default=10, help="Top N numbers to show")
    parser.add_argument("--window", type=int, default=30, help="Recent window size")
    args = parser.parse_args()

    draws = load_draws_from_csv(args.csv_path)
    if not draws:
        raise SystemExit("No data in CSV.")

    front_counter, back_counter = compute_freq(draws)
    front_recent, back_recent = recent_trends(draws, args.window)
    gaps_front = gap_stats(draws, "front")
    gaps_back = gap_stats(draws, "back")
    sums = sum_stats(draws)
    odd_even = odd_even_stats(draws)
    front_combos, back_combos = combo_count(draws)

    print("Total draws:", len(draws))
    print("\nTop front numbers:", format_top(front_counter, args.top))
    print("Top back numbers:", format_top(back_counter, args.top))
    print(f"\nRecent {args.window} draws (front):", format_top(front_recent, args.top))
    print(f"Recent {args.window} draws (back):", format_top(back_recent, args.top))

    print("\nSum stats:")
    for k, v in sums.items():
        print(f"  {k}: {v:.2f}")

    print("\nOdd/Even distribution (front):")
    for k, v in odd_even["front_odd_even"].most_common():
        print(f"  {k}: {v}")
    print("Odd/Even distribution (back):")
    for k, v in odd_even["back_odd_even"].most_common():
        print(f"  {k}: {v}")

    print("\nLargest gaps (front):")
    for n, stats in sorted(gaps_front.items(), key=lambda x: x[1]["max_gap"], reverse=True)[: args.top]:
        print(f"  {n}: {stats}")
    print("Largest gaps (back):")
    for n, stats in sorted(gaps_back.items(), key=lambda x: x[1]["max_gap"], reverse=True)[: args.top]:
        print(f"  {n}: {stats}")

    print("\nMost common front combinations:")
    for combo, cnt in front_combos.most_common(5):
        print(f"  {combo}: {cnt}")
    print("Most common back combinations:")
    for combo, cnt in back_combos.most_common(5):
        print(f"  {combo}: {cnt}")


if __name__ == "__main__":
    main()
