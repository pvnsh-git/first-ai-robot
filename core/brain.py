import requests
from core.memory import Memory

# Using Ollama (free, local AI)
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2"  # Use "llama3.2:1b" for even faster responses

# System prompt for faster, shorter responses
SYSTEM_PROMPT = "You are Arjun, a helpful voice assistant. Keep responses brief and conversational - max 2 sentences. Be direct."

memory = Memory()

def think(user_input: str) -> str:
    memory.add_user(user_input)
    
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + memory.get()

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "stream": False,
                "options": {
                    "num_predict": 100  # Limit response length
                }
            },
            timeout=30
        )
        response.raise_for_status()
        
        reply = response.json()["message"]["content"]
        memory.add_assistant(reply)
        return reply
    
    except requests.exceptions.ConnectionError:
        return "Sorry, I can't connect to Ollama. Please make sure Ollama is running. Start it with: ollama serve"
    
    except Exception as e:
        return f"Sorry, something went wrong: {str(e)}"
