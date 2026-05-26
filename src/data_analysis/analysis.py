import pandas as pd
import numpy as np
from pathlib import Path


def load_csv(path: str | Path, **kwargs) -> pd.DataFrame:
    """加载 CSV 文件"""
    return pd.read_csv(path, **kwargs)


def summary_stats(df: pd.DataFrame) -> pd.DataFrame:
    """生成数据摘要统计"""
    stats = df.describe(include="all").T
    stats["missing"] = df.isnull().sum()
    stats["missing_pct"] = df.isnull().mean() * 100
    stats["dtype"] = df.dtypes
    return stats


def detect_outliers(df: pd.DataFrame, col: str, method: str = "iqr", threshold: float = 1.5) -> pd.Series:
    """检测异常值"""
    if method == "iqr":
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - threshold * IQR
        upper = Q3 + threshold * IQR
        return (df[col] < lower) | (df[col] > upper)

    if method == "zscore":
        z = np.abs((df[col] - df[col].mean()) / df[col].std())
        return z > threshold

    raise ValueError(f"Unknown method: {method}")
