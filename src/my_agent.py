import os
from dotenv import load_dotenv
from langchain.agents import create_agent
load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")

def build_agent():
    agent = create_agent(model = 'gpt-6-luna')
    return agent

