from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from datetime import datetime

today = datetime.now().strftime(
    "%Y-%m-%d %H:%M"
)


def create_pdf_report(
    report_text,
    output_file="reports/research_report.pdf"
):

    doc = SimpleDocTemplate(
        output_file
    )

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "AI Research Report",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1, 12)
    )

    report = Paragraph(
        report_text.replace(
            "\n",
            "<br/>"
        ),
        styles["BodyText"]
    )

    content.append(report)

    doc.build(content)

    return output_file