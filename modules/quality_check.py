import pandas as pd
from datetime import datetime


def missing_values(df):
    """
    Returns missing values for each column.
    """

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    return missing.reset_index().rename(
        columns={
            "index": "Column",
            0: "Missing Values",
        }
    )


def duplicate_records(df):
    """
    Returns duplicate rows.
    """

    duplicates = df[df.duplicated()]

    return duplicates


def duplicate_count(df):
    """
    Number of duplicate rows.
    """

    return df.duplicated().sum()


def data_completeness(df):
    """
    Overall completeness percentage.
    """

    total_cells = df.shape[0] * df.shape[1]

    missing = df.isnull().sum().sum()

    completeness = ((total_cells - missing) / total_cells) * 100

    return round(completeness, 2)


def invalid_salary(offer_df):
    """
    Detect negative or zero salary.
    """

    possible_columns = [
        "salary_offered",
        "salary",
        "offered_salary",
    ]

    for col in possible_columns:

        if col in offer_df.columns:

            return offer_df[
                offer_df[col] <= 0
            ]

    return pd.DataFrame()


def invalid_status(offer_df):
    """
    Detect invalid offer status.
    """

    if "offer_status" not in offer_df.columns:
        return pd.DataFrame()

    valid = [
        "accepted",
        "pending",
        "rejected",
        "expired",
    ]

    return offer_df[
        ~offer_df["offer_status"]
        .astype(str)
        .str.lower()
        .isin(valid)
    ]


def future_dates(offer_df):
    """
    Detect dates in the future.
    """

    today = pd.Timestamp.today()

    date_columns = [
        "offer_sent_date",
        "offer_viewed_date",
        "acceptance_date",
        "offer_expiry_date",
    ]

    invalid = pd.DataFrame()

    for col in date_columns:

        if col in offer_df.columns:

            temp = offer_df[
                offer_df[col] > today
            ]

            invalid = pd.concat(
                [invalid, temp],
                ignore_index=True,
            )

    return invalid.drop_duplicates()


def expired_pending_offers(offer_df):
    """
    Pending offers whose expiry date has passed.
    """

    if (
        "offer_status" not in offer_df.columns
        or "offer_expiry_date" not in offer_df.columns
    ):
        return pd.DataFrame()

    today = pd.Timestamp.today()

    return offer_df[
        (
            offer_df["offer_status"]
            .astype(str)
            .str.lower()
            == "pending"
        )
        &
        (
            offer_df["offer_expiry_date"]
            < today
        )
    ]


def freshness_check(offer_df):
    """
    Days since latest record.
    """

    date_columns = [
        "acceptance_date",
        "offer_sent_date",
        "offer_viewed_date",
    ]

    latest = None

    for col in date_columns:

        if col in offer_df.columns:

            value = offer_df[col].max()

            if pd.notnull(value):

                if latest is None or value > latest:

                    latest = value

    if latest is None:

        return "No Date Available"

    days = (
        datetime.today() - latest.to_pydatetime()
    ).days

    return f"{days} day(s) ago"


def quality_summary(offer_df):
    """
    Dashboard summary.
    """

    summary = {
        "Total Records": len(offer_df),
        "Duplicate Records": duplicate_count(
            offer_df
        ),
        "Missing Values": int(
            offer_df.isnull().sum().sum()
        ),
        "Completeness (%)": data_completeness(
            offer_df
        ),
        "Invalid Status": len(
            invalid_status(offer_df)
        ),
        "Invalid Salary": len(
            invalid_salary(offer_df)
        ),
        "Future Dates": len(
            future_dates(offer_df)
        ),
        "Expired Pending Offers": len(
            expired_pending_offers(
                offer_df
            )
        ),
        "Last Data Refresh": freshness_check(
            offer_df
        ),
    }

    return pd.DataFrame(
        summary.items(),
        columns=["Check", "Value"],
    )