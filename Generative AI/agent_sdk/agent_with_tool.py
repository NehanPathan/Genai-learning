from dotenv import load_dotenv
import requests
from agents import Agent, Runner
from agents import WebSearchTool, function_tool

load_dotenv()


@function_tool()
def get_weather(city: str) -> str:
    """
    Get the current weather for a given city.
    Args:
        city (str): The name of the city to get the weather for.
    """

    url = f"https://wttr.in/{city.lower()}?format=%c+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return response.text.strip()


hello_agent = Agent[any](
    name="Hello World Agent",
    instructions="You are an agent that greets the user and helps them ans using emjois and in funny way.",
    tools=[WebSearchTool(), get_weather],  # Hosted tool  # Function tool
)

result = Runner.run_sync(
    # hello_agent, "What is on https://github.com/NehanPathan website?"
    hello_agent,
    "What is the weather in Ahmedabad today?",
)

print(result.final_output)
