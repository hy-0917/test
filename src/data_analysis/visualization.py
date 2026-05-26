import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def set_style():
    """设置统一样式"""
    sns.set_theme(style="whitegrid", palette="muted")
    plt.rcParams["figure.figsize"] = (10, 6)
    plt.rcParams["figure.dpi"] = 120


def plot_distribution(df: pd.DataFrame, col: str, bins: int = 30):
    """绘制分布图"""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.histplot(df[col], bins=bins, kde=True, ax=axes[0])
    axes[0].set_title(f"{col} 分布")
    sns.boxplot(y=df[col], ax=axes[1])
    axes[1].set_title(f"{col} 箱线图")
    plt.tight_layout()
    return fig


def plot_correlation(df: pd.DataFrame):
    """绘制相关性热图"""
    numeric = df.select_dtypes(include="number")
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(numeric.corr(), annot=True, cmap="RdBu_r", center=0, ax=ax)
    ax.set_title("相关性热图")
    plt.tight_layout()
    return fig


def plot_missing(df: pd.DataFrame):
    """绘制缺失值图"""
    missing = df.isnull().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    if missing.empty:
        return None
    fig, ax = plt.subplots(figsize=(10, 5))
    missing.plot(kind="bar", ax=ax)
    ax.set_title("缺失值数量")
    ax.set_ylabel("数量")
    plt.tight_layout()
    return fig
