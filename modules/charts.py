import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def offer_status_pie(offer_df):
    """
    Offer Status Distribution
    """

    if "offer_status" not in offer_df.columns:
        return go.Figure()

    status = (
        offer_df["offer_status"]
        .value_counts()
        .reset_index()
    )

    status.columns = ["Status", "Count"]

    fig = px.pie(
        status,
        names="Status",
        values="Count",
        title="Offer Status Distribution",
        hole=0.45,
    )

    fig.update_layout(height=450)

    return fig


def acceptance_funnel(offer_df):
    """
    Acceptance Funnel
    """

    if "offer_status" not in offer_df.columns:
        return go.Figure()

    total = len(offer_df)

    accepted = (
        offer_df["offer_status"]
        .astype(str)
        .str.lower()
        .eq("accepted")
        .sum()
    )

    rejected = (
        offer_df["offer_status"]
        .astype(str)
        .str.lower()
        .eq("rejected")
        .sum()
    )

    pending = (
        offer_df["offer_status"]
        .astype(str)
        .str.lower()
        .eq("pending")
        .sum()
    )

    fig = go.Figure(
        go.Funnel(
            y=[
                "Offers Sent",
                "Accepted",
                "Pending",
                "Rejected",
            ],
            x=[
                total,
                accepted,
                pending,
                rejected,
            ],
        )
    )

    fig.update_layout(
        title="Offer Acceptance Funnel",
        height=500,
    )

    return fig


def daily_acceptance_trend(offer_df):
    """
    Daily Accepted Offers
    """

    if (
        "acceptance_date" not in offer_df.columns
        or "offer_status" not in offer_df.columns
    ):
        return go.Figure()

    df = offer_df.copy()

    df = df[
        df["offer_status"]
        .astype(str)
        .str.lower()
        == "accepted"
    ]

    if df.empty:
        return go.Figure()

    trend = (
        df.groupby("acceptance_date")
        .size()
        .reset_index(name="Accepted")
    )

    fig = px.line(
        trend,
        x="acceptance_date",
        y="Accepted",
        markers=True,
        title="Daily Acceptance Trend",
    )

    fig.update_layout(height=450)

    return fig


def department_acceptance_chart(df):
    """
    Department Acceptance Rate
    """

    if df.empty:
        return go.Figure()

    fig = px.bar(
        df,
        x="department",
        y="Acceptance_Rate",
        text="Acceptance_Rate",
        title="Department-wise Acceptance Rate",
    )

    fig.update_layout(height=450)

    return fig


def recruiter_chart(df):
    """
    Recruiter Leaderboard
    """

    if df.empty:
        return go.Figure()

    fig = px.bar(
        df.sort_values(
            "Acceptance_Rate",
            ascending=False,
        ),
        x="recruiter",
        y="Acceptance_Rate",
        text="Acceptance_Rate",
        title="Recruiter Performance",
    )

    fig.update_layout(height=450)

    return fig


def salary_distribution(offer_df):
    """
    Salary Distribution
    """

    possible = [
        "salary_offered",
        "salary",
        "offered_salary",
    ]

    col = None

    for c in possible:
        if c in offer_df.columns:
            col = c
            break

    if col is None:
        return go.Figure()

    fig = px.histogram(
        offer_df,
        x=col,
        nbins=25,
        title="Salary Distribution",
    )

    fig.update_layout(height=450)

    return fig


def hiring_decision_chart(recruitment_df):
    """
    Hiring Decision Distribution
    """

    decision_col = None

    for col in recruitment_df.columns:
        if "decision" in col.lower():
            decision_col = col
            break

    if decision_col is None:
        return go.Figure()

    decision = (
        recruitment_df[decision_col]
        .value_counts()
        .reset_index()
    )

    decision.columns = [
        "Decision",
        "Count",
    ]

    fig = px.bar(
        decision,
        x="Decision",
        y="Count",
        text="Count",
        title="Hiring Decision Distribution",
    )

    fig.update_layout(height=450)

    return fig


def experience_vs_hiring(recruitment_df):
    """
    Experience vs Hiring
    """

    exp_col = None
    decision_col = None

    for col in recruitment_df.columns:

        if "experience" in col.lower():
            exp_col = col

        if "decision" in col.lower():
            decision_col = col

    if exp_col is None or decision_col is None:
        return go.Figure()

    fig = px.box(
        recruitment_df,
        x=decision_col,
        y=exp_col,
        title="Experience vs Hiring Decision",
    )

    fig.update_layout(height=450)

    return fig


def interview_score_distribution(recruitment_df):
    """
    Interview Score Distribution
    """

    score_col = None

    for col in recruitment_df.columns:

        if "interview" in col.lower():
            score_col = col
            break

    if score_col is None:
        return go.Figure()

    fig = px.histogram(
        recruitment_df,
        x=score_col,
        nbins=20,
        title="Interview Score Distribution",
    )

    fig.update_layout(height=450)

    return fig


def correlation_heatmap(recruitment_df):
    """
    Correlation Heatmap
    """

    numeric_df = recruitment_df.select_dtypes(
        include="number"
    )

    if numeric_df.empty:
        return go.Figure()

    corr = numeric_df.corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        title="Correlation Heatmap",
        aspect="auto",
    )

    fig.update_layout(height=650)

    return fig