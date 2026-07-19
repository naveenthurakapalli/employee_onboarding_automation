from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_employee_report(df):

    pdf = SimpleDocTemplate("Employee_Report.pdf")

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Employee Onboarding Report",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            f"Total Employee Records : {len(df)}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 12))

    pdf.build(elements)