import os
from agent import Agent

#This is my OpenRouter API key
API_KEY = os.getenv("OPENROUTER_API_KEY")

#This creates an agent where i can pass the API key
agent = Agent(API_KEY)

#starts program loop
agent.run()
