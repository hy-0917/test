# data-analysis

Python 数据分析库。src layout，打包入口在 `pyproject.toml`，`[tool.setuptools.packages.find] where = ["src"]`。

## Setup

```bash
pip install -e .[dev]    # 安装所有依赖（含 dev：pytest/pytest-cov）
```

`scikit-learn` 在 `requirements.txt` 中但**不在** `pyproject.toml` 的 `dependencies` 里；若需要则手动装。

## Commands

```bash
pytest                           # 自动发现 tests/
pytest --cov=src/data_analysis   # 带覆盖率的测试
```

## 架构

- `src/data_analysis/` — 唯一 Python 包，无 `__main__.py`，无 CLI 入口，库模式使用
  - `analysis.py` — `load_csv`、`summary_stats`、`detect_outliers`
  - `visualization.py` — `set_style`、`plot_distribution`、`plot_correlation`、`plot_missing`
- `tests/test_analysis.py` — 仅覆盖 `analysis.py`，`visualization.py` 无测试
- `notebooks/` — 空目录，预期放 Jupyter notebook（jupyter 为正式依赖）

## 数据文件

`data/raw/` 和 `data/processed/` 存放数据集。`*.csv`/`*.xlsx`/`*.parquet` 全部在 `.gitignore` 中，不会提交。

## 风格

- 无 linter/formatter/typechecker/CI/pre-commit 配置
- 注释和 docstring 使用中文
