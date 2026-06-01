import subprocess

def speak(text: str):
    try:
        print(f"Nova: {text}")
        # Use Mac's built-in text to speech — Samantha is the clearest voice
        subprocess.run(["say", "-v", "Samantha", "-r", "175", text])
    except Exception as e:
        print(f"TTS error: {e}")
        print(f"Nova (text only): {text}")