from ast import While
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
from tools import get_ram_info
import json

ram_tool = {
    "type": "function",
    "name": "get_ram_info",
    "description": "Get the computer's total RAM, available RAM and percentage of RAM currently in use.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
    },
    "strict": True
}

available_tools = {
    "get_ram_info": get_ram_info
}

class Agent:
    def __init__(self):
        # setup code for the agent
        self.name = "Robot"
        self.client = OpenAI()
        self.model = "gpt-5-mini"
        self.tools = [
            {"type": "web_search"},
            ram_tool
        ]

    def run(self, task):
        # logic to execute the task
        response = self.client.responses.create(
            model = self.model,
            input = task,
            tools = self.tools
        )

        while True:

            if response.output_text:
                return response.output_text

            for item in response.output:
                if item.type == "function_call":
                    tool = available_tools.get(item.name)

                    if tool is None:
                        raise ValueError(f"Unknown tool: {item.name}")

                    print(f"[TOOL CALL] {item.name}()")
                    result = tool()
                    print(f"[TOOL RESULT] {result}")

                    tool_output = {
                        "type": "function_call_output",
                        "call_id": item.call_id,
                        "output": json.dumps(result)
                    }

                    response = self.client.responses.create(
                        model = self.model,
                        previous_response_id = response.id,
                        input = [tool_output],
                        tools = self.tools
                    )

            return response.output_text