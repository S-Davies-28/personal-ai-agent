import os
from dotenv import load_dotenv
from agent import Agent

agent = Agent()
task = input("Input a task: ")
result = agent.run(task)
print(result)