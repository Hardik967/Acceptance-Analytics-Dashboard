import pandas as pd


def total_applications(recruitment_df):
    """
    Total number of applications.
    """
    return len(recruitment_df)


def total_hired(recruitment_df):
    """
    Total hired candidates.
    """
    for col in recruitment_df.columns:
        if "hiring" in col.lower() or "decision" in col.lower():
            return recruitment_df[col].astype(str).str.lower().isin(
                ["1", "yes", "hired", "true"]
            ).sum()
    return 0


def total_offers_sent(offer_df):
    """
    Total offers sent.
    """
    return len(offer_df)


def offers_accepted(offer_df):
    """
    Total accepted offers.
    """
    if "offer_status" in offer_df.columns:
        return offer_df["offer_status"].astype(str).str.lower().eq("accepted").sum()
    return 0


def offers_rejected(offer_df):
    """
    Total rejected offers.
    """
    if "offer_status" in offer_df.columns:
        return offer_df["offer_status"].astype(str).str.lower().eq("rejected").sum()
    return 0


def pending_offers(offer_df):
    """
    Total pending offers.
    """
    if "offer_status" in offer_df.columns:
        return offer_df["offer_status"].astype(str).str.lower().eq("pending").sum()
    return 0


def expired_offers(offer_df):
    """
    Total expired offers.
    """
    if "offer_status" in offer_df.columns:
        return offer_df["offer_status"].astype(str).str.lower().eq("expired").sum()
    return 0


def acceptance_rate(offer_df):
    """
    Acceptance percentage.
    """
    total = total_offers_sent(offer_df)

    if total == 0:
        return 0

    accepted = offers_accepted(offer_df)

    return round((accepted / total) * 100, 2)


def esign_completion_rate(offer_df):
    """
    eSign completion percentage.
    """

    possible_columns = [
        "esign_completed",
        "esign_status",
        "esign"
    ]

    for col in possible_columns:

        if col in offer_df.columns:

            completed = offer_df[col].astype(str).str.lower().isin(
                ["yes", "completed", "true", "1"]
            ).sum()

            return round((completed / len(offer_df)) * 100, 2)

    return 0


def average_acceptance_time(offer_df):
    """
    Average number of days taken to accept an offer.
    """

    if (
        "offer_sent_date" not in offer_df.columns
        or "acceptance_date" not in offer_df.columns
    ):
        return 0

    df = offer_df.copy()

    df = df.dropna(subset=["offer_sent_date", "acceptance_date"])

    if len(df) == 0:
        return 0

    df["days_taken"] = (
        df["acceptance_date"] - df["offer_sent_date"]
    ).dt.days

    return round(df["days_taken"].mean(), 2)


def recruiter_performance(offer_df):
    """
    Recruiter-wise performance.
    """

    if "recruiter" not in offer_df.columns:
        return pd.DataFrame()

    performance = (
        offer_df.groupby("recruiter")
        .agg(
            Offers_Sent=("recruiter", "count"),
            Accepted=(
                "offer_status",
                lambda x: x.astype(str)
                .str.lower()
                .eq("accepted")
                .sum(),
            ),
        )
        .reset_index()
    )

    performance["Acceptance_Rate"] = round(
        performance["Accepted"] / performance["Offers_Sent"] * 100,
        2,
    )

    return performance


def department_acceptance(offer_df):
    """
    Department-wise acceptance.
    """

    if (
        "department" not in offer_df.columns
        or "offer_status" not in offer_df.columns
    ):
        return pd.DataFrame()

    dept = (
        offer_df.groupby("department")
        .agg(
            Offers=("department", "count"),
            Accepted=(
                "offer_status",
                lambda x: x.astype(str)
                .str.lower()
                .eq("accepted")
                .sum(),
            ),
        )
        .reset_index()
    )

    dept["Acceptance_Rate"] = round(
        dept["Accepted"] / dept["Offers"] * 100,
        2,
    )

    return dept


def location_acceptance(offer_df):
    """
    Location-wise acceptance.
    """

    if (
        "location" not in offer_df.columns
        or "offer_status" not in offer_df.columns
    ):
        return pd.DataFrame()

    loc = (
        offer_df.groupby("location")
        .agg(
            Offers=("location", "count"),
            Accepted=(
                "offer_status",
                lambda x: x.astype(str)
                .str.lower()
                .eq("accepted")
                .sum(),
            ),
        )
        .reset_index()
    )

    loc["Acceptance_Rate"] = round(
        loc["Accepted"] / loc["Offers"] * 100,
        2,
    )

    return loc