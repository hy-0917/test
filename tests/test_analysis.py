import pandas as pd
import numpy as np
from data_analysis.analysis import summary_stats, detect_outliers


def test_summary_stats():
    df = pd.DataFrame({"a": [1, 2, 3, None], "b": ["x", "y", "z", "w"]})
    stats = summary_stats(df)
    assert "missing" in stats.columns
    assert stats.loc["a", "missing"] == 1
    assert stats.loc["b", "missing"] == 0


def test_detect_outliers_iqr():
    df = pd.DataFrame({"v": [1, 2, 3, 4, 5, 100]})
    outliers = detect_outliers(df, "v", method="iqr")
    assert outliers.sum() == 1
    assert outliers.iloc[-1] is True


def test_detect_outliers_zscore():
    df = pd.DataFrame({"v": [1, 1, 1, 1, 1, 100]})
    outliers = detect_outliers(df, "v", method="zscore", threshold=2)
    assert outliers.sum() == 1
