
import subprocess
import sounddevice as sd
import numpy as np
import tempfile
import wave
import pyttsx3
import time
import whisper

# --- Recording settings ---
DURATION = 5  # seconds
FS = 16000    # sample rate

# Load Whisper model once
whisper_model = whisper.load_model("small")

def record_voice():
    print("Recording for 5 seconds...")
    audio = sd.rec(int(DURATION * FS), samplerate=FS, channels=1, dtype='int16')
    sd.wait()
    
    # Save to temp WAV file
    tmpfile = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    with wave.open(tmpfile.name, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # int16
        wf.setframerate(FS)
        wf.writeframes(audio.tobytes())
    return tmpfile.name

def speech_to_text(audio_file):
    print("Transcribing audio with Whisper (no ffmpeg)...")
    
    # Load WAV manually
    with wave.open(audio_file, 'rb') as wf:
        frames = wf.readframes(wf.getnframes())
        audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0

    # Whisper expects float32 numpy array
    result = whisper_model.transcribe(audio, fp16=False)
    print("You said:", result['text'])
    return result['text']

def query_qwen(prompt):
    print("Querying Qwen...")
    try:
        # Use 'ollama run' instead of 'query'
        result = subprocess.run(
            ["ollama", "run", "qwen:7b", prompt],
            capture_output=True, text=True
        )
        output = result.stdout.strip()
        if not output:
            output = "Qwen did not return a response."
        return output
    except Exception as e:
        print("Error querying Qwen:", e)
        return "Sorry, I couldn't process that."

def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def main():
    print("=== Free Voice Agent (Windows, no ffmpeg, Ollama run) ===")
    while True:
        try:
            audio_file = record_voice()
            user_text = speech_to_text(audio_file)
            if user_text.lower() in ["exit", "quit"]:
                print("Exiting...")
                break
            response = query_qwen(user_text)
            print("Qwen:", response)
            speak_text(response)
            time.sleep(1)
        except KeyboardInterrupt:
            print("\nUser interrupted. Exiting...")
            break

if __name__ == "__main__":
    main()
