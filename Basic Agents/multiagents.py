from agno.agent import Agent
from agno.models.groq import Groq
import os
from dotenv import load_dotenv


load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

# Web Agent - Just simulates search-style reasoning
web_agent = Agent(
    name="Web Agent",
    role="Search and summarize information from general knowledge",
    model=Groq(id="llama3-8b-8192"),
    tools=[],  
    instructions="Be clear and informative. Use markdown if helpful.",
    show_tool_calls=False,
    markdown=True,
)

# Finance Agent -Reasoning only, no tool-based real-time data
finance_agent = Agent(
    name="Finance Agent",
    role="Analyze and compare stock investment options",
    model=Groq(id="llama3-8b-8192"),
    tools=[], 
    instructions="Use markdown tables to compare companies. Base insights on general trends.",
    show_tool_calls=False,
    markdown=True,
)


agent_team = Agent(
    team=[web_agent, finance_agent],
    model=Groq(id="llama3-8b-8192"),
    tools=[],  
    instructions=[
        "Work as a team to analyze Tesla, NVDA, and Apple.",
        "Use markdown tables if needed.",
        "Suggest which company is best for long-term investment."
    ],
    show_tool_calls=False,
    markdown=True,
)

# Query the team agent
agent_team.print_response("Analyze Tesla, NVDA, and Apple and suggest which is best to invest in for the long term.")
