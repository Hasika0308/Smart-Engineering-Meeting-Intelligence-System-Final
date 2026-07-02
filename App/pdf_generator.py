from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
import os

# ============================================
# PROJECT PATHS
# ============================================

BASE_FOLDER = r"C:\Users\91900\Desktop\PROJECT\Code"

MEETINGS_FOLDER = os.path.join(
    BASE_FOLDER,
    "Meetings"
)

CONFIG_FOLDER = os.path.join(
    BASE_FOLDER,
    "Config"
)

CURRENT_MEETING_FILE = os.path.join(
    CONFIG_FOLDER,
    "current_meeting.txt"
)

# ============================================
# READ CURRENT MEETING
# ============================================

with open(CURRENT_MEETING_FILE, "r") as f:
    meeting_name = f.read().strip()

meeting_folder = os.path.join(
    MEETINGS_FOLDER,
    meeting_name
)

print(f"Generating PDF for: {meeting_name}")

# ============================================
# FILE PATHS
# ============================================

transcript_path = os.path.join(
    meeting_folder,
    "transcript.txt"
)

summary_path = os.path.join(
    meeting_folder,
    "summary.txt"
)

actions_path = os.path.join(
    meeting_folder,
    "action_items.txt"
)

risks_path = os.path.join(
    meeting_folder,
    "risks.txt"
)

pdf_path = os.path.join(
    meeting_folder,
    "Meeting_Report.pdf"
)

# ============================================
# READ FILES
# ============================================

with open(transcript_path, "r", encoding="utf-8") as f:
    transcript = f.read()

with open(summary_path, "r", encoding="utf-8") as f:
    summary = f.read()

with open(actions_path, "r", encoding="utf-8") as f:
    actions = f.read()

with open(risks_path, "r", encoding="utf-8") as f:
    risks = f.read()

# ============================================
# CREATE PDF
# ============================================

doc = SimpleDocTemplate(pdf_path)

styles = getSampleStyleSheet()

content = []

content.append(
    Paragraph(
        "Smart Engineering Meeting Intelligence System",
        styles["Title"]
    )
)

content.append(
    Paragraph(
        f"Meeting : {meeting_name}",
        styles["Heading2"]
    )
)

content.append(
    Paragraph(
        "Meeting Transcript",
        styles["Heading1"]
    )
)

content.append(
    Paragraph(
        transcript,
        styles["BodyText"]
    )
)

content.append(PageBreak())

content.append(
    Paragraph(
        "Meeting Summary",
        styles["Heading1"]
    )
)

content.append(
    Paragraph(
        summary,
        styles["BodyText"]
    )
)

content.append(
    Paragraph(
        "Action Items",
        styles["Heading1"]
    )
)

content.append(
    Paragraph(
        actions,
        styles["BodyText"]
    )
)

content.append(
    Paragraph(
        "Risks",
        styles["Heading1"]
    )
)

content.append(
    Paragraph(
        risks,
        styles["BodyText"]
    )
)

doc.build(content)

print("PDF Generated Successfully!")