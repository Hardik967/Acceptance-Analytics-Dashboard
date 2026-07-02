import pandas as pd


def load_recruitment_data():
    df = pd.read_csv("data/recruitment_mydata.csv")
    return df


def load_offer_data():
    df = pd.read_csv("data/offer_acceptance_events.csv")
    return df


def clean_offer_data(df):
    """
    Basic cleaning for offer acceptance dataset.
    """

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Convert date columns if present
    date_cols = [
        "offer_sent_date",
        "offer_viewed_date",
        "acceptance_date",
        "offer_expiry_date"
    ]

    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


def clean_recruitment_data(df):
    """
    Basic cleaning for recruitment dataset.
    """

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df