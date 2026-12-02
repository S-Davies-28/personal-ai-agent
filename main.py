import os
from dotenv import load_dotenv
from agent import Agent

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

agent = Agent()
task = input("Input a task: ")
result = agent.run(task)
print(result)

print(bool(api_key))