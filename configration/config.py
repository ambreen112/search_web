from decouple import config
from tavily import TavilyClient
from agents import AsyncOpenAI, OpenAIChatCompletionsModel


# Environment variable se key lo
api_key = config("TAVILY_API_KEY")
key = config("GEMINI_API_KEY")
base_url = config("base_url")


client = TavilyClient(api_key=api_key)
client = AsyncOpenAI( api_key=key, base_url=base_url)


model = OpenAIChatCompletionsModel(
     model="gemini-2.5-flash",
     openai_client=client
)
   

                     



print("Tavily client initialized:", client)