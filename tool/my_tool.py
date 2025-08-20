
from agents import function_tool
from configration.config import config
from tavily import TavilyClient

# Tavily client initialize correctly
tavily_client = TavilyClient(api_key=config("TAVILY_API_KEY"))

@function_tool
async def weather_tool(city: str) -> str:
    """
    Search for the current weather in a given city using Tavily.
    """
    query = f"current weather in {city}"

    results = tavily_client.search(
        query=query,
         search_depth="basic",
         max_results=5,
         include_answer=True
    )
    
    

    # # concise answer if available
    answer = results.get("answer")
    if answer:
        return f" Weather in {city}: {answer}"

    


