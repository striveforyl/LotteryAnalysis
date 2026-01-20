# LotteryAnalysis

Layered Python project for analyzing DLT (Super Lotto) draws.

## Project layout

- `src/dao/` CSV data access
- `src/service/` analysis logic
- `src/api/` CLI entry
- `src/models/` data models
- `src/utils/` validation utilities
- `data/` place your CSV data here

## CSV format

```csv
draw_id,date,front1,front2,front3,front4,front5,back1,back2
2023001,2023-01-02,1,5,9,12,35,2,8
```

## Run

```powershell
python main.py data/your_file.csv --top 10 --window 30
```

Or:

```powershell
python -m src.api.cli data/your_file.csv
```
