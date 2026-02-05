from core.listener import listen
from core.speaker import speak

def run():
    speak("Robot online. I am listening.")

    while True:
        command = listen()

        if not command:
            speak("Sorry, I did not catch that.")
            continue

        if "exit" in command.lower():
            speak("Shutting down. Goodbye.")
            break

        speak(f"You said {command}")

if __name__ == "__main__":
    run()
