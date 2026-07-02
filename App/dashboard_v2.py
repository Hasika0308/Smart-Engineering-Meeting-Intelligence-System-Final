import streamlit as st
import os
import sys
import shutil
import subprocess
from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Smart Engineering Meeting Intelligence System",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

/* ===========================
MAIN PAGE
=========================== */

.stApp{
    background:#F5F7FB;
}

/* ===========================
SIDEBAR
=========================== */

section[data-testid="stSidebar"]{

    background:linear-gradient(
        180deg,
        #0B1F4D,
        #12386F
    );

    color:white;
}

/* Sidebar text */

section[data-testid="stSidebar"] *{

    color:white !important;

}

/* ===========================
TITLE
=========================== */

h1{

    color:#183B70;

    font-size:48px;

    font-weight:800;

}

h2{

    color:#2563EB;

    font-weight:700;

}

h3{

    color:#2563EB;

}

/* ===========================
TEXT
=========================== */

p{

    color:#64748B;

}

label{

    color:#334155 !important;

}

/* ===========================
DIVIDER
=========================== */

hr{

    border:1px solid #DDE5EF;

}

/* ===========================
CARDS
=========================== */

[data-testid="metric-container"]{

    background:white;

    border:1px solid #E5E7EB;

    border-radius:18px;

    padding:20px;

    box-shadow:0 8px 18px rgba(0,0,0,.06);

}

/* ===========================
UPLOAD BOX
=========================== */

[data-testid="stFileUploader"]{

    background:white;

    border:2px dashed #2563EB;

    border-radius:18px;

    padding:18px;

    box-shadow:0 8px 18px rgba(0,0,0,.05);

}

/* ===========================
TEXT AREA
=========================== */

textarea{

    background:white !important;

    color:#111827 !important;

    border-radius:14px !important;

    border:1px solid #D1D5DB !important;

}

/* ===============================
BUTTON
=============================== */

.stButton > button {

    width: 100%;

    background: linear-gradient(
        90deg,
        #2563EB,
        #3B82F6
    );

    color: #FFFFFF !important;

    font-size: 18px;

    font-weight: 700;

    border: none;

    border-radius: 12px;

    padding: 12px 20px;

    cursor: pointer;

    transition: all 0.3s ease;

    box-shadow: 0 4px 12px rgba(37,99,235,0.35);
}

/* Hover */

.stButton > button:hover {

    background: linear-gradient(
        90deg,
        #1D4ED8,
        #2563EB
    );

    color: white !important;

    transform: translateY(-2px);

}

/* Active */

.stButton > button:active {

    transform: scale(0.98);

}

/* Force button text to white */

.stButton > button p,
.stButton > button span,
.stButton > button div {

    color: white !important;

}
/* ===========================
SUCCESS
=========================== */

.stSuccess{

    background:#E8F8EE;

    border-left:5px solid #22C55E;

    color:#166534;

    border-radius:10px;

}

/* ===========================
INFO
=========================== */

.stInfo{

    background:#EFF6FF;

    border-left:5px solid #2563EB;

    color:#1E40AF;

    border-radius:10px;

}

/* ===========================
ERROR
=========================== */

.stError{

    background:#FEF2F2;

    border-left:5px solid #EF4444;

    color:#991B1B;

    border-radius:10px;

}

/* ===========================
TABS
=========================== */

button[data-baseweb="tab"]{

    font-size:17px;

    font-weight:600;

    color:#334155;

}

button[data-baseweb="tab"][aria-selected="true"]{

    color:#2563EB;

    border-bottom:3px solid #2563EB;

}

/* ===========================
DOWNLOAD BUTTONS
=========================== */

.stDownloadButton>button{

    background:white;

    color:#2563EB;

    border:2px solid #2563EB;

    border-radius:12px;

    font-weight:bold;

}

.stDownloadButton>button:hover{

    background:#2563EB;

    color:white;

}

/* ===========================
SELECTBOX
=========================== */

div[data-baseweb="select"]{

    border-radius:10px;

}

/* ===========================
EXPANDERS
=========================== */

.streamlit-expanderHeader{

    color:#183B70;

    font-weight:bold;

}

</style>
""", unsafe_allow_html=True)

# =====================================================
# PROJECT PATHS
# =====================================================

import os

BASE_FOLDER = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

APP_FOLDER = os.path.join(BASE_FOLDER,"App")

MEETINGS_FOLDER = os.path.join(BASE_FOLDER,"Meetings")

CONFIG_FOLDER = os.path.join(BASE_FOLDER,"Config")

CURRENT_MEETING_FILE = os.path.join(
    CONFIG_FOLDER,
    "current_meeting.txt"
)

os.makedirs(MEETINGS_FOLDER,exist_ok=True)
os.makedirs(CONFIG_FOLDER,exist_ok=True)

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def create_new_meeting():

    meetings=[]

    for folder in os.listdir(MEETINGS_FOLDER):

        if folder.startswith("Meeting_"):

            meetings.append(folder)

    if len(meetings)==0:

        meeting_number=1

    else:

        numbers=[]

        for folder in meetings:

            numbers.append(
                int(folder.split("_")[1])
            )

        meeting_number=max(numbers)+1

    meeting_name=f"Meeting_{meeting_number:03d}"

    meeting_path=os.path.join(
        MEETINGS_FOLDER,
        meeting_name
    )

    os.makedirs(
        meeting_path,
        exist_ok=True
    )

    with open(
        CURRENT_MEETING_FILE,
        "w"
    ) as f:

        f.write(meeting_name)

    return meeting_name,meeting_path


def get_meetings():

    meetings=[]

    for folder in os.listdir(MEETINGS_FOLDER):

        if folder.startswith("Meeting_"):

            meetings.append(folder)

    meetings.sort(reverse=True)

    return meetings

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🤖 Meeting Intelligence")

st.sidebar.success("🟢 System Ready")

st.sidebar.markdown("---")

# ==========================================
# PREVIOUS MEETINGS
# ==========================================

st.sidebar.subheader("📂 Previous Meetings")

meeting_list = get_meetings()

if meeting_list:

    selected_meeting = st.sidebar.selectbox(
        "Select Meeting",
        meeting_list
    )

else:

    selected_meeting = None
    st.sidebar.info("No meetings available.")
# ==========================================
# MODULES
# ==========================================

st.sidebar.subheader("Modules")

st.sidebar.write("🎤 Audio Upload")
st.sidebar.write("📝 Whisper AI")
st.sidebar.write("🧠 Gemini AI")
st.sidebar.write("⚠ Risk Detection")
st.sidebar.write("📄 PDF Generator")

st.sidebar.markdown("---")

st.sidebar.info("Version 2.0")

# =====================================================
# TITLE
# =====================================================

st.title("🤖 Smart Engineering Meeting Intelligence System")

st.caption("AI-Powered Engineering Meeting Analytics Platform")

# ==========================================
# STATUS CARDS
# ==========================================

st.success("🟢 AI Meeting Intelligence System is Ready")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div style="
        background:white;
        border-radius:15px;
        padding:20px;
        box-shadow:0px 4px 12px rgba(0,0,0,0.08);
        border-left:6px solid #2563EB;
    ">
        <h4>🎙 Whisper AI</h4>
        <p style="color:green;"><b>● Ready</b></p>
        <small>Speech-to-Text Engine</small>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div style="
        background:white;
        border-radius:15px;
        padding:20px;
        box-shadow:0px 4px 12px rgba(0,0,0,0.08);
        border-left:6px solid #9333EA;
    ">
        <h4>🧠 Gemini AI</h4>
        <p style="color:green;"><b>● Ready</b></p>
        <small>Meeting Analysis Engine</small>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div style="
        background:white;
        border-radius:15px;
        padding:20px;
        box-shadow:0px 4px 12px rgba(0,0,0,0.08);
        border-left:6px solid #F97316;
    ">
        <h4>📄 PDF Generator</h4>
        <p style="color:green;"><b>● Ready</b></p>
        <small>Automatic Report Generator</small>
    </div>
    """, unsafe_allow_html=True)

st.divider()
# =====================================================
# UPLOAD & PROCESS SECTION
# =====================================================

st.header("🎤 Meeting Processing")

left, right = st.columns([2, 1], gap="large")

# -----------------------------
# LEFT CARD - Upload
# -----------------------------
with left:

    st.markdown("""
    <div style="
        background:white;
        padding:20px;
        border-radius:18px;
        box-shadow:0px 4px 15px rgba(0,0,0,0.08);
        border:1px solid #E5E7EB;
    ">
    <h3 style="color:#2563EB;">1. Upload Meeting Audio</h3>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose an Audio File",
        type=["mp3", "wav", "mp4"]
    )

    if uploaded_file:
        st.success(f"📁 {uploaded_file.name}")

# -----------------------------
# RIGHT CARD - Process
# -----------------------------
with right:

    st.markdown("""
    <div style="
        background:white;
        padding:20px;
        border-radius:18px;
        box-shadow:0px 4px 15px rgba(0,0,0,0.08);
        border:1px solid #E5E7EB;
        height:130px;
    ">
    <h3 style="color:#2563EB;">2. Process Meeting</h3>
    <p>Click the button below to start AI processing.</p>
    </div>
    """, unsafe_allow_html=True)

    process = st.button(
        "▶ Process Meeting",
        use_container_width=True
    )

    if process:

        if uploaded_file is None:

            st.error("Please upload an audio file first.")

        else:

            meeting_name, meeting_path = create_new_meeting()
            selected_meeting = meeting_name

            audio_path = os.path.join(
                meeting_path,
                uploaded_file.name
            )

            with open(audio_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            st.success("Meeting Created Successfully")

            with st.spinner("🎙 Whisper AI is processing..."):
                subprocess.run([
                    sys.executable,
                    os.path.join(APP_FOLDER, "transcribe.py")
                    ])
                st.success("✅ Transcript Generated")
                with st.spinner("🧠 Gemini AI is generating summary..."):
                    subprocess.run([
                        sys.executable,
                        os.path.join(APP_FOLDER, "summary.py")
                        ])
                    st.success("✅ Summary Generated")
                    with st.spinner("📄 Generating PDF Report..."):
                        subprocess.run([
                            sys.executable,
                            os.path.join(APP_FOLDER, "pdf_generator.py")
                            ])
                        st.success("✅ PDF Generated Successfully")
                        st.success("🎉 Meeting Process Completed!")
                        st.rerun()

# =====================================================
# LOAD CURRENT MEETING FILES
# =====================================================

transcript = ""
summary = ""
actions = ""
risks = ""

try:

    with open(CURRENT_MEETING_FILE, "r") as f:
        current_meeting = f.read().strip()

    if selected_meeting is not None:
        current_meeting = selected_meeting

    meeting_folder = os.path.join(
        MEETINGS_FOLDER,
        current_meeting
    )

    transcript_file = os.path.join(
        meeting_folder,
        "transcript.txt"
    )

    summary_file = os.path.join(
        meeting_folder,
        "summary.txt"
    )

    actions_file = os.path.join(
        meeting_folder,
        "action_items.txt"
    )

    risks_file = os.path.join(
        meeting_folder,
        "risks.txt"
    )

    if os.path.exists(transcript_file):
        with open(transcript_file, "r", encoding="utf-8") as f:
            transcript = f.read()

    if os.path.exists(summary_file):
        with open(summary_file, "r", encoding="utf-8") as f:
            summary = f.read()

    if os.path.exists(actions_file):
        with open(actions_file, "r", encoding="utf-8") as f:
            actions = f.read()

    if os.path.exists(risks_file):
        with open(risks_file, "r", encoding="utf-8") as f:
            risks = f.read()

except Exception as e:
    st.error(f"Error loading meeting: {e}")


# =====================================================
# MEETING ANALYTICS
# =====================================================

st.markdown("## 📊 Meeting Analytics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="📅 Meetings",
        value=len(get_meetings())
    )

with col2:
    st.metric(
        label="✅ Action Items",
        value=len(actions.splitlines()) if actions.strip() else 0
    )

with col3:
    st.metric(
        label="⚠ Risks",
        value=len(risks.splitlines()) if risks.strip() else 0
    )

with col4:
    st.metric(
        label="📝 Transcript Words",
        value=len(transcript.split()) if transcript.strip() else 0
    )
# =====================================================
# CURRENT MEETING
# =====================================================

try:

    st.markdown("## 📋 Current Meeting")

    info1, info2, info3 = st.columns(3)

    with info1:

        st.info(f"**Meeting:** {current_meeting}")

    with info2:

        st.info(f"**Date:** {datetime.now().strftime('%d-%m-%Y')}")

    with info3:

        st.info(f"**Time:** {datetime.now().strftime('%I:%M %p')}")

except:
    pass
# =====================================================
# AI RESULTS
# =====================================================

st.markdown("## 📑 AI Generated Results")

tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Transcript",
    "📄 Summary",
    "✅ Action Items",
    "⚠ Risks"
])

with tab1:

    st.markdown("### Meeting Transcript")

    st.text_area(
    "",
    transcript,
    height=350,
    key=f"transcript_{current_meeting}"
)

with tab2:

    st.markdown("### Meeting Summary")

    st.text_area(
        "",
        summary,
        height=350,
        key="summary_box"
    )

with tab3:

    st.markdown("### Action Items")

    st.text_area(
        "",
        actions,
        height=350,
        key="action_box"
    )

with tab4:

    st.markdown("### Risks")

    st.text_area(
        "",
        risks,
        height=350,
        key="risk_box"
    )
# =====================================================
# DOWNLOADS
# =====================================================

st.divider()

st.header("⬇ Downloads")

download_col1, download_col2, download_col3 = st.columns(3)

with download_col1:

    st.download_button(
        "📄 Download Transcript",
        transcript,
        file_name="transcript.txt"
    )

with download_col2:

    st.download_button(
        "📑 Download Summary",
        summary,
        file_name="summary.txt"
    )

with download_col3:

    st.download_button(
        "✅ Download Action Items",
        actions,
        file_name="action_items.txt"
    )
    st.divider()

st.markdown(
"""
<div style='text-align:center;
padding:20px;
color:gray;'>

© 2026 Smart Engineering Meeting Intelligence System

Built using Streamlit • Whisper AI • Gemini AI

Version 2.0

</div>
""",
unsafe_allow_html=True
)
st.markdown("## 📥 Downloads")

pdf_path = os.path.join(
    meeting_folder,
    "Meeting_Report.pdf"
)

if os.path.exists(pdf_path):

    with open(pdf_path, "rb") as pdf:

        st.download_button(
            "📄 Download PDF Report",
            pdf,
            file_name=f"{current_meeting}.pdf",
            mime="application/pdf"
        )