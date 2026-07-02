import whisper
import os

print("Loading Whisper Model...")

model = whisper.load_model("base")

print("Whisper Model Loaded!")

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
# FIND AUDIO FILE
# ============================================

audio_file = None

for file in os.listdir(meeting_folder):

    if file.endswith((".mp3", ".wav", ".mp4")):

        audio_file = os.path.join(
            meeting_folder,
            file
        )

        break

if audio_file is None:

    raise Exception("No audio file found!")

print(f"Audio File : {audio_file}")

# ============================================
# TRANSCRIBE
# ============================================

print("Transcribing...")

result = model.transcribe(audio_file)

print("Transcription Completed!")

# ============================================
# SAVE TRANSCRIPT
# ============================================

transcript_path = os.path.join(
    meeting_folder,
    "transcript.txt"
)

with open(
    transcript_path,
    "w",
    encoding="utf-8"
) as f:

    f.write(result["text"])

print("Transcript Saved!")

print(result["text"])