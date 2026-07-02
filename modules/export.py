import pandas as pd
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


# -------------------------------------------------------
# Convert DataFrame to CSV
# -------------------------------------------------------

def dataframe_to_csv(df):
    """
    Returns CSV bytes for Streamlit download.
    """

    return df.to_csv(index=False).encode("utf-8")


# -------------------------------------------------------
# Generate PDF Report
# -------------------------------------------------------

def generate_pdf_report(
    metrics,
    filename="reports/Acceptance_Analytics_Report.pdf",
):
    """
    Generates PDF report.
    """

    styles = getSampleStyleSheet()

    document = SimpleDocTemplate(filename)

    elements = []

    elements.append(
        Paragraph(
            "Acceptance Analytics Dashboard Report",
            styles["Heading1"],
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Key Performance Indicators",
            styles["Heading2"],
        )
    )

    elements.append(Spacer(1, 10))

    table_data = [["Metric", "Value"]]

    for key, value in metrics.items():

        table_data.append([key, str(value)])

    table = Table(table_data)

    table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.darkblue,
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white,
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    1,
                    colors.black,
                ),
                (
                    "BACKGROUND",
                    (0, 1),
                    (-1, -1),
                    colors.beige,
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold",
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, 0),
                    10,
                ),
            ]
        )
    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Generated using Acceptance Analytics Dashboard",
            styles["Normal"],
        )
    )

    document.build(elements)

    return filename


# -------------------------------------------------------
# Metrics Dictionary
# -------------------------------------------------------

def metrics_dictionary(metrics):
    """
    Convert metrics dictionary into DataFrame.
    """

    return pd.DataFrame(
        {
            "Metric": list(metrics.keys()),
            "Value": list(metrics.values()),
        }
    )