import speech_recognition as sr
import faster_whisper
import os
import numpy as np

recognizer = sr.Recognizer()
recognizer.pause_threshold = 1.5
recognizer.energy_threshold = 200  # lower = more sensitive
recognizer.dynamic_energy_threshold = True

print("Loading Whisper model...")
whisper_model = faster_whisper.WhisperModel(
    "small",  # upgraded from base — much better accuracy
    device="cpu",
    compute_type="int8"
)
print("Whisper ready.")

def listen() -> str:
    with sr.Microphone() as source:
        print("🎙️  Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
            print("⚙️  Transcribing...")

            wav_bytes = audio.get_wav_data()
            tmp_path = "/tmp/nova_input.wav"
            with open(tmp_path, "wb") as f:
                f.write(wav_bytes)

            if os.path.getsize(tmp_path) < 500:
                return ""

            segments, info = whisper_model.transcribe(
                tmp_path,
                beam_size=5,
                language="en",
                vad_filter=True,  # filters out silence automatically
                vad_parameters=dict(min_silence_duration_ms=500)
            )
            text = " ".join([s.text for s in segments]).strip()

            # Filter out whisper hallucinations (dots, single chars)
            if len(text) < 3 or text in [".", "..", "...", ". . .", ". . . ."]:
                return ""

            print(f"You said: {text}")
            return text

        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except Exception as e:
            print(f"STT error: {e}")
            return ""