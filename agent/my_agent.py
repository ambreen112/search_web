from agents import Agent
from configration.config import model
from tool.my_tool import weather_tool


searching_agent = Agent(
    name= "Searching Agent",
    instructions="You are web searching agent",
    model=model, 
    tools=[weather_tool],
   
)