LiveKit Project

A simple LiveKit-based Python project for real-time audio/video or voice recording and processing.

Features

Record audio using Python (sounddevice, wave).

Save recordings as WAV files.

Whisper model integration for speech recognition.

Fully .env friendly for secrets (API keys, tokens).

Clean Git history without .env.

Getting Started
1. Clone the repository
git clone https://github.com/Adhav4210/Livekit.git
cd Livekit

2. Setup virtual environment
python -m venv venv
# Activate venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Windows CMD:
.\venv\Scripts\activate.bat
# Linux / Mac:
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt


Make sure your .env file exists in the project root (see .env.example).

Usage
Record audio
python agent.py


Records for 5 seconds by default.

Saves temporary WAV file.

Processes with Whisper model (speech-to-text).

Configure your .env
# Example .env
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret


Do not commit .env — it’s already removed from Git history and added to .gitignore.

Git Tips

.env is ignored by Git:

echo ".env" >> .gitignore


To remove .env from Git history (already done):

git filter-repo --path .env --invert-paths --force


Push cleaned repo:

git push -u origin main --force

License

MIT License © Adhavan Vadivel
