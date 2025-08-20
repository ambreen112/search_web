from configration.config import config
from agents import Runner,set_tracing_disabled
from agent.my_agent import searching_agent


set_tracing_disabled(True)

user_input = input("enter your prompt")

res = Runner.run_sync(
    starting_agent= searching_agent,
    input=user_input
)


print(res.final_output)







