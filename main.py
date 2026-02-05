from core.listener import listen
from core.speaker import speak, change_voice, stop_speaking, is_speaking
from core.brain import think
import threading
import time

# Flag to track if user interrupted
interrupted_command = None

def listen_for_interrupt():
    """Listen in background while robot is speaking."""
    global interrupted_command
    interrupted_command = listen()
    if interrupted_command and is_speaking():
        print("⚡ Interrupted!")
        stop_speaking()

# Wake words to activate the robot
WAKE_WORDS = [
    "hey arjun", "hello arjun", "arjun", "hi arjun",
    "wake up arjun",
]

# Sleep words to put robot in sleep mode
SLEEP_WORDS = ["goodbye", "goodbye arjun", "good bye arjun", "bye arjun", "sleep", "stop", "rest arjun"]

# Shutdown words to completely exit
SHUTDOWN_WORDS = ["shut down", "shut up arjun", "shut up", "quite arjun", "quite", "shutdown", "exit", "quit", "terminate"]

# Voice change commands
VOICE_CHANGE_WORDS = ["change your voice", "change voice", "switch voice","switch", "different voice", "new voice"]

def wait_for_wake_word():
    """Listen for wake word to activate the robot."""
    print("💤 Arjun sleeping... Say 'Hey Arjun' to wake me up!")
    
    while True:
        command = listen()
        if not command:
            continue
        
        cmd = command.lower()
        
        # Check for complete shutdown
        if any(word in cmd for word in SHUTDOWN_WORDS):
            speak("Shutting down completely. Goodbye!")
            return False
        
        # Check for wake word
        if any(word in cmd for word in WAKE_WORDS):
            speak("I'm awake! How can I help you?")
            return True

def speak_interruptible(text: str):
    """Speak text but allow interruption. Returns interrupted command if any."""
    global interrupted_command
    interrupted_command = None
    
    # Start listening in background
    listener_thread = threading.Thread(target=listen_for_interrupt, daemon=True)
    listener_thread.start()
    
    # Speak (non-blocking)
    speak(text, wait=False)
    
    # Wait for speech to finish or interrupt
    while is_speaking():
        time.sleep(0.1)
        if interrupted_command:
            break
    
    # Wait a bit for listener to finish if not interrupted
    listener_thread.join(timeout=0.5)
    
    return interrupted_command

def process_command(cmd: str):
    """Process a command and return (should_continue, should_break)."""
    cmd_lower = cmd.lower()
    
    # Check for sleep mode
    if any(word in cmd_lower for word in SLEEP_WORDS):
        speak("Going to sleep. Say 'Hey Arjun' to wake me up.")
        if not wait_for_wake_word():
            return (False, True)  # Break
        return (True, False)  # Continue
    
    # Check for shutdown
    if any(word in cmd_lower for word in SHUTDOWN_WORDS):
        speak("Shutting down. Goodbye!")
        return (False, True)  # Break
    
    # Check for voice change
    if any(word in cmd_lower for word in VOICE_CHANGE_WORDS):
        new_voice = change_voice()
        speak(f"Voice changed to {new_voice}. How do I sound now?")
        return (True, False)  # Continue
    
    # Normal conversation - interruptible response
    response = think(cmd)
    interrupt = speak_interruptible(response)
    
    if interrupt:
        # Process the interrupt immediately
        return process_command(interrupt)
    
    return (True, False)  # Continue normally

def run():
    speak("Hi! This is Arjun! How may I help you?")

    while True:
        command = listen()

        if not command:
            continue

        should_continue, should_break = process_command(command)
        
        if should_break:
            break

if __name__ == "__main__":
    run()
