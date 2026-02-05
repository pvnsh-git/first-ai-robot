import subprocess
import platform

def speak(text: str):
    """
    Speaks the given text using the system's text-to-speech.
    Uses macOS 'say' command for reliability on Mac.
    """
    print(f"🔊 Robot: {text}")
    
    if platform.system() == "Darwin":  # macOS
        subprocess.run(["say", text])
    else:
        # Fallback to pyttsx3 for other platforms
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
