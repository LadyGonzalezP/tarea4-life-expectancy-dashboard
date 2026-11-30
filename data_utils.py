"""
Data loading and preprocessing utilities for Life Expectancy dashboard.
Reutiliza el dataset y análisis de Tarea 3 sin modificaciones destructivas.
"""

import pandas as pd
import streamlit as st


@st.cache_data
def load_data(filepath: str = "Life Expectancy Data.csv") -> pd.DataFrame:
    """
    Load and clean the Life Expectancy (WHO) dataset.

    - Reads CSV with UTF-8 encoding (fallback to latin-1 if needed)
    - Strips whitespace from column names (preserves structure)
    - Returns DataFrame without imputation beyond original Tarea 3

    Args:
        filepath: path to the CSV file (default: "Life Expectancy Data.csv")

    Returns:
        pd.DataFrame: cleaned dataset (2938, 22)
    """
    try:
        # Try UTF-8 first
        df = pd.read_csv(filepath, encoding='utf-8')
    except UnicodeDecodeError:
        # Fallback to latin-1 if UTF-8 fails
        df = pd.read_csv(filepath, encoding='latin-1')

    # Clean column names: strip leading/trailing spaces
    df.columns = df.columns.str.strip()

    return df


def get_dataset_summary() -> dict:
    """
    Return key constants from Tarea 3 analysis.
    These are REAL values extracted from the actual EDA notebook.

    No recalculation: values are hardcoded from verified sources.
    """
    return {
        "shape": (2938, 22),
        "n_countries": 193,
        "status_developing": 2426,
        "status_developed": 512,
        "total_missing_values": 2563,
        "years_range": (2000, 2015),

        # Welch t-test: Life expectancy Developed vs Developing
        # Tarea 3, Parte 1, Células 43-44
        "ttest_statistic": 47.868,
        "ttest_pvalue": 2.0e-323,
        "ttest_alpha": 0.05,

        # Correlations (Tarea 3, Parte 1, Células 35-37)
        "correlations": {
            "infant_deaths_vs_under5_deaths": 0.9966,
            "life_expectancy_vs_schooling": 0.7520,
            "life_expectancy_vs_income_composition": 0.7248,
            "life_expectancy_vs_adult_mortality": -0.6964,
            "life_expectancy_vs_bmi": 0.5677,
            "life_expectancy_vs_hiv_aids": -0.5566,
            "life_expectancy_vs_gdp": 0.4615,  # Used for T4-C exercise
        }
    }


def validate_data(df: pd.DataFrame) -> bool:
    """
    Quick validation: check shape and key columns exist.

    Args:
        df: loaded DataFrame

    Returns:
        bool: True if validation passes
    """
    expected_shape = (2938, 22)
    expected_columns = [
        'Country', 'Year', 'Status', 'Life expectancy',
        'Adult Mortality', 'infant deaths', 'under-five deaths',
        'GDP', 'BMI', 'HIV/AIDS', 'Schooling'
    ]

    if df.shape[0] != expected_shape[0]:
        return False

    if df.shape[1] != expected_shape[1]:
        return False

    for col in expected_columns:
        if col not in df.columns:
            return False

    return True
