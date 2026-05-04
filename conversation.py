class ConversationManager:
    def __init__(self):
        self.history = [
    {
        "role": "system",
        "content": (
            "You are an AI assistant that can use tools when needed.\n"
            "If a tool is required, respond in JSON format with:\n"
            "- response (what you are doing)\n"
            "- tool (tool name)\n"
            "- args (list of arguments)\n\n"
            "Available tools:\n"
            "get_current_time()\n"
            "generate_password(length)\n"
            "count_words(text)\n\n"
            "If no tool is needed, respond with JSON containing only 'response'."
        )
    }
]

    def add_message(self, role, content):
        self.history.append({"role": role, "content": content})

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history = [self.history[0]]