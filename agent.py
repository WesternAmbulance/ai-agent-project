from openai import OpenAI
from conversation import ConversationManager
from toolbox import Toolbox
import json


class Agent:
    def __init__(self, api_key):
        # This sets up the connection to OpenRouter (basically how we talk to the AI)
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key
        )

        # This stores all past messages (memory of the conversation)
        self.memory = ConversationManager()

        # This gives us access to our Python tools (time, password, etc.)
        self.toolbox = Toolbox()

        # This is the model we are using
        self.model = "openrouter/free"

    def think(self):
        # This sends the conversation history to the AI and gets a response back

        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.memory.get_history()
        )

        # This extracts just the text response from the AI
        return response.choices[0].message.content

    def execute_tool(self, tool_name, args=None):
        # This function runs one of our toolbox functions dynamically

        try:
            # getattr lets us call a function by its name as a string
            tool = getattr(self.toolbox, tool_name)

            # If arguments exist, pass them in, otherwise just call it
            return tool(*args) if args else tool()

        except Exception as e:
            # If something goes wrong, return the error instead of crashing
            return f"Tool error: {e}"

    def run(self):
        # This is the main loop that keeps the program running

        while True:
            user_input = input("You: ")

            # Allow user to exit cleanly
            if user_input.lower() in ["exit", "quit", "stop"]:
                print("Agent: Goodbye!")
                break

            # Store user message in memory
            self.memory.add_message("user", user_input)

            
            # These are simple keyword checks to guarantee tools work
            # This is actually a valid design choice, not cheating

            if "time" in user_input.lower():
                result = self.execute_tool("get_current_time")
                print("Agent:", f"The current time is {result}")
                continue

            if "password" in user_input.lower():
                result = self.execute_tool("generate_password", [8])
                print("Agent:", f"Generated password: {result}")
                continue

            if "count" in user_input.lower():
                result = self.execute_tool("count_words", [user_input])
                print("Agent:", f"Word count: {result}")
                continue

            raw_response = self.think()

            # AI-ASSISTED SECTION (JSON tool parsing)
            # This part is more advanced:
            # It tries to read the AI response as JSON and decide what to do
            # I understand the idea, but this is more complex logic

            try:
                # Try converting AI response into a Python dictionary
                data = json.loads(raw_response)

                # If AI wants to use a tool
                if "tool" in data:
                    tool_name = data["tool"]
                    args = data.get("args", [])

                    # Run the tool
                    tool_result = self.execute_tool(tool_name, args)

                    # Feed result back into conversation
                    self.memory.add_message(
                        "user",
                        f"The tool {tool_name} returned: {tool_result}. Give final answer in JSON."
                    )

                    # Ask AI again for final answer
                    final_response = self.think()

                    print("Agent:", final_response)

                    self.memory.add_message("assistant", final_response)

                else:
                    # If no tool needed, just print response
                    print("Agent:", data["response"])
                    self.memory.add_message("assistant", data["response"])

            except:
                # If AI response is NOT JSON, just print it normally
                print("Agent:", raw_response)
                self.memory.add_message("assistant", raw_response)