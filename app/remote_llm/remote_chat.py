import os
from ollama import Client
from dotenv import load_dotenv

# Load environment variables from a .env file into the application's environment.
load_dotenv()

class LLMClient:

    def __init__(self):
        #get an environment variable
        self.host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    
        #gets an environment variable
        self.model = os.getenv("OLLAMA_MODEL", "qwen3.5:4b")
        #
        self.client = Client(
            host=self.host
        )

    def chat(self, messages, tools=None):
        # Send a chat request to the LLM model with the provided messages and optional tools.
        response = self.client.chat(
            model=self.model,
            messages=messages,
            tools=tools or []
        )

        return response