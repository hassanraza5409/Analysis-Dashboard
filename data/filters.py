# filters.py: filtering functions and sidebar filters for the dashboard

import pandas as pd  # for working with tabular data
import streamlit as st  # for the sidebar widgets


def filter_data(
    df: pd.DataFrame,
    regions: list[str] | None = None,
    countries: list[str] | None = None,
    start_date=None,
    end_date=None,
) -> pd.DataFrame:
    """Return the rows that match all the chosen filters.

    A filter left empty (None or []) is ignored.
    """
    # Start with every row selected, then narrow down
    mask = pd.Series(True, index=df.index)

    # Keep only the chosen WHO regions
    if regions:
        mask &= df["WHO_region"].isin(regions)

    # Keep only the chosen countries
    if countries:
        mask &= df["Country"].isin(countries)

    # Convert the date column once so dates compare correctly
    dates = pd.to_datetime(df["Date_reported"])

    # Keep rows on or after the start date
    if start_date:
        mask &= dates >= pd.to_datetime(start_date)

    # Keep rows on or before the end date
    if end_date:
        mask &= dates <= pd.to_datetime(end_date)

    # Return a copy so the main data is never changed
    return df[mask].copy()


def get_regions(df: pd.DataFrame) -> list[str]:
    """Return the sorted list of WHO regions, for a dropdown."""
    return sorted(df["WHO_region"].dropna().unique())


def get_countries(df: pd.DataFrame, regions: list[str] | None = None) -> list[str]:
    """Return the sorted list of countries, limited to the chosen regions."""
    return sorted(filter_data(df, regions=regions)["Country"].unique())


def get_date_range(df: pd.DataFrame):
    """Return the first and last report dates in the data."""
    dates = pd.to_datetime(df["Date_reported"])
    return dates.min().date(), dates.max().date()


def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Show the filters in the sidebar and return the filtered data."""
    st.sidebar.header("Filters")

    # Region filter (empty means all regions)
    regions = st.sidebar.multiselect("WHO region", get_regions(df))

    # Country filter, showing only countries from the chosen regions
    countries = st.sidebar.multiselect("Country", get_countries(df, regions))

    # Date range filter, starting with the full range
    first_date, last_date = get_date_range(df)
    selected = st.sidebar.date_input(
        "Date range",
        value=(first_date, last_date),
        min_value=first_date,
        max_value=last_date,
    )

    # While the user is still picking, only the start date is available
    start_date = selected[0] if len(selected) > 0 else None
    end_date = selected[1] if len(selected) > 1 else None

    return filter_data(df, regions, countries, start_date, end_date)