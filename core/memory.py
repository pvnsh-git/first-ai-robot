class Memory:
    def __init__(self):
        self.messages = [
            {"role": "system", "content": "You are a helpful AI robot assistant."}
        ]

    def add_user(self, text: str):
        self.messages.append({"role": "user", "content": text})

    def add_assistant(self, text: str):
        self.messages.append({"role": "assistant", "content": text})

    def get(self):
        return self.messages[-10:]  # keep context small
