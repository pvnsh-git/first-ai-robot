import speech_recognition as sr
import sounddevice as sd
import numpy as np

recognizer = sr.Recognizer()

def listen(timeout: int = 5) -> str | None:
    """
    Listens to microphone and returns recognized text.
    Returns None if nothing is understood.
    """
    try:
        samplerate = 16000
        print("🎙️ Listening...")

        audio_data = sd.rec(
            int(timeout * samplerate),
            samplerate=samplerate,
            channels=1,
            dtype=np.int16
        )
        sd.wait()

        audio = sr.AudioData(
            audio_data.tobytes(),
            samplerate,
            2
        )

        text = recognizer.recognize_google(audio)
        print(f"🗣️ You said: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return None
    except Exception as e:
        print(f"⚠️ Error: {e}")
        return None
