from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()

spanish_agent = Agent[any](
    name="Spanish Translator Agent",
    instructions="You are an agent that translates English text to Spanish.",
)

french_agent = Agent[any](
    name="French Translator Agent",
    instructions="You are an agent that translates English text to French.",
)

orchestrator_agent = Agent[any](
    name="Orchestrator Agent",
    instructions="You are an orchestrator agent that decides which translator agent to use based on the user's request.",
    tools=[
        spanish_agent.as_tool(
            tool_name="spanish_translator_tool",
            tool_description="Use this tool to translate English text to Spanish.",
        ),
        french_agent.as_tool(
            tool_name="french_translator_tool",
            tool_description="Use this tool to translate English text to French.",
        ),
    ],
)

result = Runner.run_sync(
    orchestrator_agent,
    "Say 'Hello, how are you?' to Spanish and French.",
)
print(result.final_output)
