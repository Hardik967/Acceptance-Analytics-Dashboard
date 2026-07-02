import streamlit as st
import pandas as pd

from modules.data_loader import (
    load_offer_data,
    load_recruitment_data,
    clean_offer_data,
    clean_recruitment_data,
)

from modules.metrics import *

from modules.charts import *

from modules.parser import *

from modules.matching import *

from modules.quality_check import *

from modules.export import *


# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Acceptance Analytics Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Acceptance Analytics Dashboard")

st.markdown(
    """
End-to-End Status Tracking & Resume Parsing Dashboard
"""
)

st.divider()


# --------------------------------------------------
# Load Data
# --------------------------------------------------

offer_df = clean_offer_data(
    load_offer_data()
)

recruitment_df = clean_recruitment_data(
    load_recruitment_data()
)


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(

    "Select Module",

    [

        "🏠 Home",

        "📈 Acceptance Analytics",

        "👥 Candidate Analytics",

        "👨‍💼 Recruiter Analytics",

        "📄 Resume Parser",

        "📋 JD Parser",

        "🎯 Resume vs JD Match",

        "✅ Data Quality",

        "📥 Export Reports",

    ],

)


# --------------------------------------------------
# Home
# --------------------------------------------------

if page == "🏠 Home":

    st.header("Project Overview")

    c1, c2 = st.columns(2)

    with c1:

        st.info(
            """
Acceptance Analytics Dashboard helps monitor
the complete recruitment pipeline from Offer
Generation to Offer Acceptance.
"""
        )

    with c2:

        st.success(
            """
Features Included

• Acceptance Analytics

• Resume Parsing

• JD Parsing

• Resume Matching

• Data Quality Monitoring

• Export Reports
"""
        )

    st.divider()

    st.subheader("Dataset Summary")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(

            "Recruitment Records",

            len(recruitment_df),

        )

    with col2:

        st.metric(

            "Offer Records",

            len(offer_df),

        )

    st.divider()

    st.subheader("Preview")

    st.dataframe(
        offer_df.head(),
        use_container_width=True,
    )


# --------------------------------------------------
# Acceptance Analytics
# --------------------------------------------------

elif page == "📈 Acceptance Analytics":

    st.header("Acceptance Analytics")

    applications = total_applications(
        recruitment_df
    )

    offers = total_offers_sent(
        offer_df
    )

    accepted = offers_accepted(
        offer_df
    )

    rejected = offers_rejected(
        offer_df
    )

    pending = pending_offers(
        offer_df
    )

    expired = expired_offers(
        offer_df
    )

    rate = acceptance_rate(
        offer_df
    )

    esign = esign_completion_rate(
        offer_df
    )

    avg_days = average_acceptance_time(
        offer_df
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Applications",
        applications,
    )

    c2.metric(
        "Offers Sent",
        offers,
    )

    c3.metric(
        "Accepted",
        accepted,
    )

    c4.metric(
        "Acceptance %",
        f"{rate}%",
    )

    c5, c6, c7, c8 = st.columns(4)

    c5.metric(
        "Rejected",
        rejected,
    )

    c6.metric(
        "Pending",
        pending,
    )

    c7.metric(
        "Expired",
        expired,
    )

    c8.metric(
        "eSign %",
        f"{esign}%",
    )

    st.metric(
        "Average Acceptance Time",
        f"{avg_days} Days",
    )

    st.divider()

# --------------------------------------------------
# Charts
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        acceptance_funnel(offer_df),
        use_container_width=True,
    )

with col2:

    st.plotly_chart(
        offer_status_pie(offer_df),
        use_container_width=True,
    )

st.divider()

st.plotly_chart(
    daily_acceptance_trend(offer_df),
    use_container_width=True,
)

st.divider()


# --------------------------------------------------
# Department Analytics
# --------------------------------------------------

st.subheader("Department-wise Acceptance")

dept_df = department_acceptance(offer_df)

if not dept_df.empty:

    st.plotly_chart(
        department_acceptance_chart(dept_df),
        use_container_width=True,
    )

    st.dataframe(
        dept_df,
        use_container_width=True,
    )

else:

    st.warning("Department data not available.")


st.divider()


# --------------------------------------------------
# Recruiter Performance
# --------------------------------------------------

st.subheader("Recruiter Performance")

recruiter_df = recruiter_performance(
    offer_df
)

if not recruiter_df.empty:

    st.plotly_chart(
        recruiter_chart(recruiter_df),
        use_container_width=True,
    )

    st.dataframe(
        recruiter_df,
        use_container_width=True,
    )

else:

    st.warning("Recruiter data not available.")


st.divider()


# --------------------------------------------------
# Salary Distribution
# --------------------------------------------------

st.subheader("Salary Distribution")

salary_fig = salary_distribution(
    offer_df
)

if len(salary_fig.data) > 0:

    st.plotly_chart(
        salary_fig,
        use_container_width=True,
    )

else:

    st.info("Salary information not available.")


st.divider()


# --------------------------------------------------
# Hiring Analytics
# --------------------------------------------------

st.subheader("Hiring Decision Analytics")

col1, col2 = st.columns(2)

with col1:

    decision_fig = hiring_decision_chart(
        recruitment_df
    )

    if len(decision_fig.data) > 0:

        st.plotly_chart(
            decision_fig,
            use_container_width=True,
        )

with col2:

    interview_fig = interview_score_distribution(
        recruitment_df
    )

    if len(interview_fig.data) > 0:

        st.plotly_chart(
            interview_fig,
            use_container_width=True,
        )

st.divider()


# --------------------------------------------------
# Experience Analysis
# --------------------------------------------------

experience_fig = experience_vs_hiring(
    recruitment_df
)

if len(experience_fig.data) > 0:

    st.plotly_chart(
        experience_fig,
        use_container_width=True,
    )

st.divider()


# --------------------------------------------------
# Correlation Heatmap
# --------------------------------------------------

heatmap = correlation_heatmap(
    recruitment_df
)

if len(heatmap.data) > 0:

    st.plotly_chart(
        heatmap,
        use_container_width=True,
    )

# --------------------------------------------------
# Candidate Analytics
# --------------------------------------------------

elif page == "👥 Candidate Analytics":

    st.header("Candidate Analytics")

    st.subheader("Recruitment Dataset")

    st.dataframe(
        recruitment_df,
        use_container_width=True,
        height=450,
    )

    st.divider()

    numeric_cols = recruitment_df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(numeric_cols) > 0:

        selected = st.selectbox(
            "Select Numeric Column",
            numeric_cols,
        )

        st.bar_chart(
            recruitment_df[selected]
        )

    st.divider()

    st.subheader("Dataset Statistics")

    st.dataframe(
        recruitment_df.describe(
            include="all"
        ),
        use_container_width=True,
    )


# --------------------------------------------------
# Recruiter Analytics
# --------------------------------------------------

elif page == "👨‍💼 Recruiter Analytics":

    st.header("Recruiter Analytics")

    recruiter_df = recruiter_performance(
        offer_df
    )

    if recruiter_df.empty:

        st.warning(
            "Recruiter information not available."
        )

    else:

        st.plotly_chart(
            recruiter_chart(
                recruiter_df
            ),
            use_container_width=True,
        )

        st.dataframe(
            recruiter_df,
            use_container_width=True,
        )

        st.divider()

        best = recruiter_df.sort_values(
            "Acceptance_Rate",
            ascending=False,
        ).iloc[0]

        worst = recruiter_df.sort_values(
            "Acceptance_Rate"
        ).iloc[0]

        c1, c2 = st.columns(2)

        with c1:

            st.success(
                f"""
Top Recruiter

{best['recruiter']}

Acceptance Rate:
{best['Acceptance_Rate']}%
"""
            )

        with c2:

            st.error(
                f"""
Lowest Recruiter

{worst['recruiter']}

Acceptance Rate:
{worst['Acceptance_Rate']}%
"""
            )


# --------------------------------------------------
# Resume Parser
# --------------------------------------------------

elif page == "📄 Resume Parser":

    st.header("Resume Parser")

    uploaded_resume = st.file_uploader(

        "Upload Resume",

        type=[
            "pdf",
            "docx",
            "txt",
        ],

        key="resume",

    )

    if uploaded_resume:

        resume = parse_resume(
            uploaded_resume
        )

        st.success(
            "Resume Parsed Successfully"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "**Name**"
            )

            st.write(
                resume["Name"]
            )

            st.write(
                "**Email**"
            )

            st.write(
                resume["Email"]
            )

            st.write(
                "**Phone**"
            )

            st.write(
                resume["Phone"]
            )

            st.write(
                "**Experience**"
            )

            st.write(
                resume["Experience"]
            )

        with col2:

            st.write(
                "**Education**"
            )

            st.write(
                ", ".join(
                    resume["Education"]
                )
            )

            st.write(
                "**Skills**"
            )

            st.write(
                ", ".join(
                    resume["Skills"]
                )
            )

        with st.expander(
            "Resume Text"
        ):

            st.write(
                resume["Raw Text"]
            )


# --------------------------------------------------
# JD Parser
# --------------------------------------------------

elif page == "📋 JD Parser":

    st.header(
        "Job Description Parser"
    )

    uploaded_jd = st.file_uploader(

        "Upload Job Description",

        type=[
            "pdf",
            "docx",
            "txt",
        ],

        key="jd",

    )

    if uploaded_jd:

        jd = parse_job_description(
            uploaded_jd
        )

        st.success(
            "JD Parsed Successfully"
        )

        st.subheader(
            "Required Skills"
        )

        st.write(
            ", ".join(
                jd["Skills Required"]
            )
        )

        st.subheader(
            "Education"
        )

        st.write(
            ", ".join(
                jd["Education Required"]
            )
        )

        st.subheader(
            "Experience"
        )

        st.write(
            jd["Experience Required"]
        )

        with st.expander(
            "JD Text"
        ):

            st.write(
                jd["Raw Text"]
            )

# --------------------------------------------------
# Resume vs JD Matching
# --------------------------------------------------

elif page == "🎯 Resume vs JD Match":

    st.header("Resume vs Job Description Matching")

    resume_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx", "txt"],
        key="match_resume",
    )

    jd_file = st.file_uploader(
        "Upload Job Description",
        type=["pdf", "docx", "txt"],
        key="match_jd",
    )

    if resume_file and jd_file:

        resume_data = parse_resume(resume_file)

        jd_data = parse_job_description(jd_file)

        report = generate_report(
            resume_data,
            jd_data,
        )

        st.success("Matching Completed")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Match %",
                f"{report['Match Percentage']}%",
            )

        with col2:

            st.metric(
                "Matching Skills",
                len(report["Matching Skills"]),
            )

        with col3:

            st.metric(
                "Missing Skills",
                len(report["Missing Skills"]),
            )

        st.divider()

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("Matching Skills")

            if report["Matching Skills"]:

                st.success(
                    ", ".join(report["Matching Skills"])
                )

            else:

                st.info("No matching skills found.")

        with c2:

            st.subheader("Missing Skills")

            if report["Missing Skills"]:

                st.error(
                    ", ".join(report["Missing Skills"])
                )

            else:

                st.success(
                    "No missing skills."
                )

        st.divider()

        st.subheader("Extra Skills")

        if report["Extra Skills"]:

            st.write(
                ", ".join(report["Extra Skills"])
            )

        else:

            st.write("None")

        st.divider()

        st.subheader("Recommendation")

        st.info(
            report["Recommendation"]
        )

        st.subheader("Candidate Strengths")

        for strength in report["Strengths"]:

            st.write("✅", strength)


# --------------------------------------------------
# Data Quality
# --------------------------------------------------

elif page == "✅ Data Quality":

    st.header("Data Quality Dashboard")

    summary = quality_summary(
        offer_df
    )

    st.subheader("Quality Summary")

    st.dataframe(
        summary,
        use_container_width=True,
    )

    st.divider()

    st.subheader("Missing Values")

    st.dataframe(
        missing_values(offer_df),
        use_container_width=True,
    )

    st.divider()

    st.subheader("Duplicate Records")

    duplicates = duplicate_records(
        offer_df
    )

    if duplicates.empty:

        st.success(
            "No duplicate records found."
        )

    else:

        st.dataframe(
            duplicates,
            use_container_width=True,
        )

    st.divider()

    st.subheader("Invalid Status")

    invalid = invalid_status(
        offer_df
    )

    if invalid.empty:

        st.success(
            "No invalid status values."
        )

    else:

        st.dataframe(
            invalid,
            use_container_width=True,
        )

    st.divider()

    st.subheader("Invalid Salary")

    salary = invalid_salary(
        offer_df
    )

    if salary.empty:

        st.success(
            "No invalid salary values."
        )

    else:

        st.dataframe(
            salary,
            use_container_width=True,
        )


# --------------------------------------------------
# Export Reports
# --------------------------------------------------

elif page == "📥 Export Reports":

    st.header("Export Reports")

    metrics = {

        "Applications":
            total_applications(
                recruitment_df
            ),

        "Offers Sent":
            total_offers_sent(
                offer_df
            ),

        "Accepted":
            offers_accepted(
                offer_df
            ),

        "Rejected":
            offers_rejected(
                offer_df
            ),

        "Pending":
            pending_offers(
                offer_df
            ),

        "Expired":
            expired_offers(
                offer_df
            ),

        "Acceptance Rate":
            acceptance_rate(
                offer_df
            ),

        "eSign Completion":
            esign_completion_rate(
                offer_df
            ),

        "Average Acceptance Time":
            average_acceptance_time(
                offer_df
            ),

    }

    st.subheader("Metrics")

    st.dataframe(
        metrics_dictionary(metrics),
        use_container_width=True,
    )

    st.divider()

    st.download_button(

        label="Download Offer Dataset (CSV)",

        data=dataframe_to_csv(
            offer_df
        ),

        file_name="offer_acceptance_data.csv",

        mime="text/csv",

    )

    st.download_button(

        label="Download Recruitment Dataset (CSV)",

        data=dataframe_to_csv(
            recruitment_df
        ),

        file_name="recruitment_data.csv",

        mime="text/csv",

    )

    st.divider()

    if st.button(
        "Generate PDF Report"
    ):

        pdf = generate_pdf_report(
            metrics
        )

        st.success(
            f"PDF Generated Successfully\n\n{pdf}"
        )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "Acceptance Analytics Dashboard | End-to-End Status Tracking & Resume Parsing"
)