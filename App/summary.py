from google import genai
import os


# ============================================
# GEMINI CLIENT
# ============================================

client = genai.Client(
    api_key="YOUR_GEMINI_API_KEY"
)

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

print(f"Current Meeting : {meeting_name}")

# ============================================
# READ TRANSCRIPT
# ============================================

transcript_path = os.path.join(
    meeting_folder,
    "transcript.txt"
)

with open(
    transcript_path,
    "r",
    encoding="utf-8"
) as file:

    transcript = file.read()

print("Transcript Loaded!")

# ============================================
# GEMINI PROMPT
# ============================================

prompt = f"""
You are an AI Meeting Assistant.

Read the meeting transcript and return ONLY the following sections.

Do not add any introduction.
Do not use Markdown.
Do not use ** or ##.

Use EXACTLY this format.

SUMMARY:
<summary>

ACTION_ITEMS:
- Owner:
- Task:
- Deadline:

RISKS:
- Risk 1
- Risk 2

Transcript:

{transcript}
"""
print("Generating Summary...")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

result = response.text

print("Summary Generated!")

# ============================================
# FILE PATHS
# ============================================

summary_path = os.path.join(
    meeting_folder,
    "summary.txt"
)

action_path = os.path.join(
    meeting_folder,
    "action_items.txt"
)

risk_path = os.path.join(
    meeting_folder,
    "risks.txt"
)

# ============================================
# EXTRACT SECTIONS
# ============================================

summary = ""
actions = ""
risks = ""

if "SUMMARY:" in result:

    summary = result.split("SUMMARY:")[1]

    if "ACTION_ITEMS:" in summary:
        summary = summary.split("ACTION_ITEMS:")[0]

if "ACTION_ITEMS:" in result:

    actions = result.split("ACTION_ITEMS:")[1]

    if "RISKS:" in actions:
        actions = actions.split("RISKS:")[0]

if "RISKS:" in result:

    risks = result.split("RISKS:")[1]

# ============================================
# SAVE FILES
# ============================================

with open(summary_path, "w", encoding="utf-8") as f:
    f.write(summary.strip())

with open(action_path, "w", encoding="utf-8") as f:
    f.write(actions.strip())

with open(risk_path, "w", encoding="utf-8") as f:
    f.write(risks.strip())

print("Files Saved Successfully!")