from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER


pdf_path = "data/campus_demo.pdf"

document = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()

title_style = styles["Title"]
title_style.alignment = TA_CENTER

heading_style = styles["Heading2"]
body_style = styles["BodyText"]

content = []

content.append(
    Paragraph(
        "CampusConnect AI - Demo Campus Knowledge Base",
        title_style
    )
)

content.append(Spacer(1, 20))

content.append(
    Paragraph("IMPORTANT: This is demo information created for development and testing.", body_style)
)

content.append(Spacer(1, 15))


# LIBRARY

content.append(Paragraph("1. Library Services", heading_style))

library_text = """
The campus library is available to students and staff during regular working hours.

Library opening hours:
Monday to Friday: 8:30 AM to 5:30 PM.
Saturday: 9:00 AM to 1:00 PM.
Sunday: Closed.

Students must carry their valid college identification card when using library services.

Students may borrow books according to the borrowing limits defined by the library.

Books should be returned on or before the due date. Late returns may result in a fine according to library rules.

Students who lose or damage a library book should contact the library department for the replacement procedure.
"""

content.append(Paragraph(library_text, body_style))
content.append(Spacer(1, 15))


# EXAMS

content.append(Paragraph("2. Examination Services", heading_style))

exam_text = """
Students must complete examination registration within the announced registration period.

The examination hall ticket should be downloaded or collected according to the instructions issued by the examination department.

Students should carry their valid college identification card and examination hall ticket when attending an examination.

The examination timetable is published through official academic communication channels.

For examination-related problems, students should contact the examination department.
"""

content.append(Paragraph(exam_text, body_style))
content.append(Spacer(1, 15))


# FEES

content.append(Paragraph("3. Fee Services", heading_style))

fees_text = """
Students can check their applicable academic fees through the designated college fee-payment system.

Students should complete fee payments before the deadline communicated by the institution.

After making a payment, students should keep the payment receipt or transaction confirmation for future reference.

If a payment is deducted but the transaction status is not updated, the student should contact the accounts or fee section with the transaction details.
"""

content.append(Paragraph(fees_text, body_style))
content.append(Spacer(1, 15))


# ACADEMICS

content.append(Paragraph("4. Academic Services", heading_style))

academic_text = """
Students should regularly check official academic announcements for timetable updates, attendance information, examinations, and academic events.

Students are expected to maintain the attendance requirement specified by their academic regulations.

For academic-related requests, students should contact their department office or academic coordinator.
"""

content.append(Paragraph(academic_text, body_style))
content.append(Spacer(1, 15))


# EVENTS

content.append(Paragraph("5. Campus Events", heading_style))

events_text = """
Campus events may include technical events, workshops, seminars, cultural activities, hackathons, and student development programs.

Event registration instructions are normally provided in the official event announcement.

Students should check the event announcement for registration deadlines, venue information, and eligibility requirements.
"""

content.append(Paragraph(events_text, body_style))
content.append(Spacer(1, 15))


# CONTACT

content.append(Paragraph("6. General Support", heading_style))

support_text = """
If the CampusConnect AI knowledge base does not contain enough information to answer a question, students should contact the appropriate campus department.

This demo knowledge base is not an official college policy document.
"""

content.append(Paragraph(support_text, body_style))


document.build(content)

print(f"Demo PDF created successfully: {pdf_path}")