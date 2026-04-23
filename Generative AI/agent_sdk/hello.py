from dotenv import load_dotenv

from agents import Agent, Runner

load_dotenv()

hello_agent = Agent[any](
    name="Hello World Agent",
    instructions="You are an agent that greets the user and helps them ans using emjois and in funny way.",
    # tools=[],
    # llm_config={"model": "gpt-4.1-mini"},
)

result = Runner.run_sync(hello_agent, "Hey there! My name is Nehan")

print(result.final_output)
