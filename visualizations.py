"""
Visualization functions for Life Expectancy dashboard.
Reuses exact code patterns from Tarea 3 Parte 3 (Células 46, 82, 304-346, 427-436).
Adapted to handle filtered data reactively.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_temporal_trend(df: pd.DataFrame) -> plt.Figure:
    """
    Evolution of average Life expectancy over time.
    Based on Tarea 3, Célula 46 + 95.

    Args:
        df: filtered DataFrame

    Returns:
        matplotlib Figure object
    """
    if df.empty:
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.text(0.5, 0.5, "Sin datos para mostrar",
                ha='center', va='center', fontsize=14)
        return fig

    # Group by Year and calculate mean Life expectancy
    tendencia_anual = df.groupby("Year")["Life expectancy"].mean().sort_index()

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(tendencia_anual.index, tendencia_anual.values, marker="o", linewidth=2, markersize=6)
    ax.set_title("Evolución de la esperanza de vida promedio por año", fontsize=14, fontweight='bold')
    ax.set_xlabel("Año", fontsize=12)
    ax.set_ylabel("Esperanza de vida (años)", fontsize=12)
    ax.grid(True, alpha=0.3)

    return fig


def plot_status_comparison(df: pd.DataFrame) -> plt.Figure:
    """
    Distribution of Life expectancy by Status (Developed/Developing).
    Based on Tarea 3, Células 304-346 (boxplot + violinplot pattern).

    Args:
        df: filtered DataFrame

    Returns:
        matplotlib Figure object
    """
    if df.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.text(0.5, 0.5, "Sin datos para mostrar",
                ha='center', va='center', fontsize=14)
        return fig

    fig, ax = plt.subplots(figsize=(10, 6))

    # Boxplot by Status
    sns.boxplot(data=df, x="Status", y="Life expectancy", ax=ax, hue="Status", legend=False)
    ax.set_title("Distribución de esperanza de vida según status de desarrollo",
                 fontsize=14, fontweight='bold')
    ax.set_xlabel("Status", fontsize=12)
    ax.set_ylabel("Esperanza de vida (años)", fontsize=12)

    return fig


def plot_gdp_vs_life_expectancy(df: pd.DataFrame) -> plt.Figure:
    """
    Scatter plot: GDP vs Life expectancy, colored by Status.
    Based on Tarea 3, Células 427-436.
    Correlation: r ≈ 0.4615 (Tarea 3, Célula 37).

    Args:
        df: filtered DataFrame

    Returns:
        matplotlib Figure object
    """
    if df.empty:
        fig, ax = plt.subplots(figsize=(12, 7))
        ax.text(0.5, 0.5, "Sin datos para mostrar",
                ha='center', va='center', fontsize=14)
        return fig

    # Remove NaN values for this plot
    df_clean = df[["GDP", "Life expectancy", "Status"]].dropna()

    if df_clean.empty:
        fig, ax = plt.subplots(figsize=(12, 7))
        ax.text(0.5, 0.5, "Sin datos válidos (GDP/Life expectancy)",
                ha='center', va='center', fontsize=14)
        return fig

    fig, ax = plt.subplots(figsize=(12, 7))

    for status in df_clean["Status"].unique():
        subset = df_clean[df_clean["Status"] == status]
        ax.scatter(subset["GDP"], subset["Life expectancy"],
                  label=status, alpha=0.6, s=50)

    ax.set_title("Relación entre PIB y esperanza de vida según status de desarrollo",
                 fontsize=14, fontweight='bold')
    ax.set_xlabel("PIB (miles de millones USD)", fontsize=12)
    ax.set_ylabel("Esperanza de vida (años)", fontsize=12)
    ax.legend(title="Status", fontsize=10)
    ax.grid(True, alpha=0.3)

    return fig
