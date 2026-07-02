import sys
import streamlit as st
import os
import shutil
import subprocess

st.set_page_config(
    page_title="Smart Engineering Meeting Intelligence System",
    layout="wide"
)
st.sidebar.title("📋 Navigation")

st.sidebar.success("System Status: Online")

st.sidebar.info("""
Modules:

• Audio Upload
• Whisper AI
• Gemini AI
• Risk Detection
• PDF Reporting
""")
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Headers */
h1, h2, h3 {
    color: #00D4FF;
}

/* Text Areas */
textarea {
    background-color: #1E1E1E !important;
    color: white !important;
    border-radius: 10px !important;
}

/* Metrics Cards */
[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #00D4FF;
    padding: 15px;
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background-color: #00D4FF;
    color: black;
    border-radius: 10px;
    font-weight: bold;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    border: 2px dashed #00D4FF;
    border-radius: 10px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
# 🤖 Smart Engineering Meeting Intelligence System

### AI-Powered Meeting Analytics Dashboard
""")
transcript = ""
summary = ""
actions = ""
risks = ""

# Upload Audio
st.header("🎤 Upload Meeting Audio")

upload_folder = r"C:\Users\91900\Desktop\PROJECT\Uploaded_Audio"

if not os.path.exists(upload_folder):
    os.makedirs(upload_folder)

uploaded_file = st.file_uploader(
    "Choose an audio file",
    type=["mp3", "wav", "mp4"]
)

if uploaded_file is not None:

    save_path = os.path.join(
        upload_folder,
        uploaded_file.name
    )

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(
        f"Uploaded Successfully: {uploaded_file.name}"
    )
# Process Meeting
if st.button("▶ Process Meeting"):

    if uploaded_file is None:
        st.error("⚠ Please upload an audio file first!")

    else:

        meetings_folder = r"C:\Users\91900\Desktop\PROJECT\Meetings"

        meeting_number = len(os.listdir(meetings_folder)) + 1

        meeting_name = f"Meeting_{meeting_number:03d}"

        meeting_folder = os.path.join(
            meetings_folder,
            meeting_name
        )

        os.makedirs(meeting_folder, exist_ok=True)

        # Copy uploaded audio
        audio_source = os.path.join(
            upload_folder,
            uploaded_file.name
        )

        shutil.copy(
            audio_source,
            os.path.join(
                meeting_folder,
                uploaded_file.name
            )
        )

        st.info("Running Whisper Transcription...")

        subprocess.run([
            sys.executable,
            r"C:\Users\91900\Desktop\PROJECT\Code\App\transcribe.py"
        ])

        st.success("Transcript Generated!")

        st.info("Generating Summary with Gemini...")

        subprocess.run([
            sys.executable,
            r"C:\Users\91900\Desktop\PROJECT\Code\App\summary.py"
        ])

        st.success("Summary Generated!")

        st.balloons()

# Copy uploaded audio into Meeting Folder
audio_source = os.path.join(
    upload_folder,
    uploaded_file.name
)

shutil.copy(
    audio_source,
    os.path.join(
        meeting_folder,
        uploaded_file.name
    )
)
st.info("Running Whisper Transcription...")
subprocess.run([
    "python",
    r"C:\Users\91900\Desktop\PROJECT\Code\App\transcribe.py"
    ])
st.success("Transcript Generated!")
st.info("Generating Summary with Gemini...")
subprocess.run([
    sys.executable,
    r"C:\Users\91900\Desktop\PROJECT\Code\App\summary.py"
    ])
st.success("Summary Generated!")
st.balloons()

# Generate PDF
if st.button("📄 Generate PDF Report"):

    st.info("Generating PDF Report...")

    subprocess.run([
        sys.executable,
        r"C:\Users\91900\Desktop\PROJECT\Code\App\pdf_generator.py"
    ])

    st.success("PDF Report Generated Successfully!")

# Read Files
try:
    with open(
        r"C:\Users\91900\Desktop\PROJECT\Code\Transcripts\transcript.txt",
        "r",
        encoding="utf-8"
    ) as file:
        transcript = file.read()
except:
    transcript = ""

try:
    with open(
        r"C:\Users\91900\Desktop\PROJECT\Code\Summaries\summary.txt",
        "r",
        encoding="utf-8"
    ) as file:
        summary = file.read()
except:
    summary = ""

try:
    with open(
        r"C:\Users\91900\Desktop\PROJECT\Code\Summaries\action_items.txt",
        "r",
        encoding="utf-8"
    ) as file:
        actions = file.read()
except:
    actions = ""

try:
    with open(
        r"C:\Users\91900\Desktop\PROJECT\Code\Summaries\risks.txt",
        "r",
        encoding="utf-8"
    ) as file:
        risks = file.read()
except:
    risks = ""

# Statistics
st.markdown("## 📈 Meeting Analytics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Action Items",
        len(actions.splitlines())
    )

with col2:
    st.metric(
        "Risks",
        len(risks.splitlines())
    )

with col3:
    st.metric(
        "Transcript Words",
        len(transcript.split())
    )

with col4:
    st.metric(
        "Summary Words",
        len(summary.split())
    )

st.divider()

# Transcript
st.header("📝 Meeting Transcript")

st.text_area(
    "Transcript",
    transcript,
    height=250
)

# Summary
st.header("📄 Meeting Summary")

st.text_area(
    "Summary",
    summary,
    height=250
)

# Action Items
st.header("✅ Action Items")

st.text_area(
    "Action Items",
    actions,
    height=200
)

# Risks
st.header("⚠ Risks")

st.text_area(
    "Risks",
    risks,
    height=200
)

st.success("Meeting Intelligence Dashboard Loaded Successfully!")