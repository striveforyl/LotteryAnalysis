# LotteryAnalysis

## 说明

本项目推荐使用本地 Python 和项目环境变量运行，避免生成 `__pycache__`。

## 无缓存运行

PowerShell：

```powershell
$env:PYTHONDONTWRITEBYTECODE="1"
python main.py
```

指定文件运行：

```powershell
$env:PYTHONDONTWRITEBYTECODE="1"
python main.py data/your_file.xlsx --top 10 --window 30
```

## VS Code 配置

项目已新增以下文件：

- `.vscode/settings.json`
- `.vscode/launch.json`
- `.env`

这些配置会优先使用本地 Python，并在 VS Code 调试运行时注入 `PYTHONDONTWRITEBYTECODE=1`。

大乐透历史数据分析项目。

## 项目结构

- `src/dao/` 数据读取
- `src/service/` 分析逻辑
- `src/api/` 命令行入口
- `src/models/` 数据模型
- `src/utils/` 校验工具
- `data/` 历史数据文件

## 依赖安装

```powershell
python -m pip install -r requirements.txt
```

当前项目至少依赖：

- `openpyxl`：读取 `xlsx` 历史数据文件

## 数据格式

当前代码支持两种输入：

1. Excel：表头为 `期号`、`开奖日期`、`前区1-5`、`后区1-2`
2. CSV：表头为 `draw_id`、`date`、`front1-5`、`back1-2`

如果不传路径，程序会优先自动读取 `data/` 目录下的 `xlsx` 文件。

## 运行

直接使用 `data/` 目录中的历史数据：

```powershell
python main.py
```

指定文件路径运行：

```powershell
python main.py data/your_file.xlsx --top 10 --window 30
```
