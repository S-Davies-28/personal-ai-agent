import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class Agent:
    def __init__(self):
        # setup code for the agent
        self.name = "Robot"
        self.client = OpenAI()

    def run(self, task):
        # logic to execute the task
        response = self.client.responses.create(
            model = "gpt-5-mini",
            input = task,
            tools = [{"type": "web_search"}]
        )

        return response.output_text