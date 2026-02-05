import subprocess
import platform
import threading

# Available voices - Male, Female, and Child options
VOICES = [
    # Males
    "Daniel", "Ralph", "Fred", "Rishi", "Eddy (English (US))", "Reed (English (US))",
    # Females
    "Samantha", "Karen", "Kathy",
    # Special
    "Junior", "Whisper"
]
VOICE_NAMES = {
    "Alex": "Alex (American Male)",
    "Fred": "Fred (American Male)",
    "Ralph": "Ralph (American Male)", 
    "Daniel": "Daniel (British Male)",
    "Rishi": "Rishi (Indian Male)",
    "Eddy (English (US))": "Eddy (Modern Male)",
    "Reed (English (US))": "Reed (Male)",
    "Samantha": "Samantha (Female)",
    "Karen": "Karen (Australian Female)",
    "Kathy": "Kathy (Female)",
    "Junior": "Junior (Child)",
    "Whisper": "Whisper (Soft voice)"
}

current_voice_index = 0
current_speech_process = None

def get_current_voice():
    return VOICES[current_voice_index]

def change_voice():
    """Cycle to the next voice and return its name."""
    global current_voice_index
    current_voice_index = (current_voice_index + 1) % len(VOICES)
    new_voice = VOICES[current_voice_index]
    return VOICE_NAMES[new_voice]

def stop_speaking():
    """Stop any ongoing speech."""
    global current_speech_process
    if current_speech_process and current_speech_process.poll() is None:
        current_speech_process.terminate()
        current_speech_process = None
        return True
    return False

def is_speaking():
    """Check if currently speaking."""
    global current_speech_process
    return current_speech_process and current_speech_process.poll() is None

def speak(text: str, wait: bool = True):
    """
    Speaks the given text using the system's text-to-speech.
    Uses macOS 'say' command for reliability on Mac.
    Set wait=False to speak in background (interruptible).
    """
    global current_speech_process
    
    # Stop any ongoing speech first
    stop_speaking()
    
    voice = VOICES[current_voice_index]
    print(f"🔊 Arjun ({voice}): {text}")
    
    if platform.system() == "Darwin":  # macOS
        current_speech_process = subprocess.Popen(["say", "-v", voice, text])
        if wait:
            current_speech_process.wait()
    else:
        # Fallback to pyttsx3 for other platforms
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
