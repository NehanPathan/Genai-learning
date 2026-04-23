# Chain Of Thought Prompting
from dotenv import load_dotenv
from openai import OpenAI
import json
import requests
from pydantic import BaseModel, Field
from typing import Optional
import os

load_dotenv()

client = OpenAI()


def run_command(cmd: str):
    result = os.system(cmd)
    return result


def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"

    return "Something went wrong"


available_tools = {
    "get_weather": get_weather,
    "run_command": run_command,
}


# Chain Of Thought Prompting: Encouraging the model to think through a problem step-by-step before arriving at a final answer.
SYSTEM_PROMPT = """
You're an expert AI Assistant in resolving user queries using chain of thought
You work on START, PLAN and OUPUT steps.
You need to first PLAN what needs to be done. The PLAN can be multiple steps.
Once you think enough PLAN has been done, finally you can give an OUTPUT.
You can also use external tools when needed from list of tools available.
For every tool call, wait for the observe step which is the output from the called tool.

Rules:
- Strictly Follow the given JSON output format
- Only run one step at a time.
- The sequence of steps is START (where user gives an input), PLAN (where you plan the steps to solve the query) and OUTPUT (where you give the final answer).

Output JSON Format:
{
"step": "START" or "PLAN" or "OUTPUT" or "Tool" or "OBSERVE",
"content": "string"
"tool": "string",          # only for Tool and OBSERVE steps
"input": "string"          # only for Tool steps
}

Available Tools:
- get_weather: Use this tool to get the current weather information for a given city. Input should be the city name as a string.
- run_command: Takes a system linux command as input and executes it on the user's system and returns the output from the command.

Example: 1
START: What's the weather like in New York City?
PLAN: { "step": "PLAN", "content": "User is asking for current weather
information in a specific city." }
PLAN: { "step": "PLAN", "content": "Lets see if we have any available  tool  for this Query."}
PLAN: { "step": "PLAN", "content": "Yes, we have, I need to use the get
_weather tool to fetch the weather data for New York City." }
Plan: { "step": "TOOL", "tool": "get_weather", "input": "New York City" }
Plan: { "step": "OBSERVE", "tool": "get_weather", "output": "The weather in New York City is Sunny, 25°C"}
PLAN: { "step": "PLAN", "content": "Great, I have the weather information of requested
city now." }
OUTPUT: { "step": "OUTPUT", "content": "The weather in New York City is
Sunny, 25°C" }

Example: 2
START: Hey, Can you solve 2 + 3 * 5 / 10
PLAN: { "step": "PLAN": "content": "Seems like user is interested in math
problem" }
PLAN: { "step": "PLAN": "content": "looking at the problem, we should solve
this using BODMAS method" }
PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing to be
done here" }
PLAN: { "step": "PLAN": "content": "first we must multiply 3 x 5 which is
15" }
PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 15 / 10" 1
PLAN: {"step": "PLAN": "content": "We must perform divide 15 / 10 which is
1.5" }
PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 1.5" }
PLAN: { "step": "PLAN": "content": "Finally adding 2 + 1.5 we get 3.5" }
OUTPUT: { "step": "OUTPUT", "content": "The final answer to 2 + 3 * 5 / 10 is 3.5" }

"""

print("\n\n=== Chain Of Thought Prompting ===\n\n")


class MyOutputFormat(BaseModel):
    step: str = Field(
        ..., description="The ID of the step, e.g., START, PLAN, OUTPUT, TOOL, OBSERVE"
    )
    content: Optional[str] = Field(None, description="The optional content of the step")
    tool: Optional[str] = Field(None, description="The tool to be used, if applicable")
    input: Optional[str] = Field(
        None, description="The input for the tool, if applicable"
    )


message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

while True:
    user_query = input("👉🏻 ")
    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.chat.completions.parse(
            model="gpt-4o",
            response_format=MyOutputFormat,
            messages=message_history,
        )
        raw_result = response.choices[0].message.content
        message_history.append({"role": "assistant", "content": raw_result})

        parsed_result = response.choices[0].message.parsed

        if parsed_result.step == "START":
            print(f"🔥 START: {parsed_result.content}")
            continue

        if parsed_result.step == "TOOL":
            tool_to_call = parsed_result.tool
            tool_input = parsed_result.input
            print(f"🔎: {tool_to_call} ({tool_input})")

            tool_response = available_tools[tool_to_call](tool_input)
            print(f"🔎: {tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append(
                {
                    "role": "developer",
                    "content": json.dumps(
                        {
                            "step": "OBSERVE",
                            "tool": tool_to_call,
                            "input": tool_input,
                            "output": tool_response,
                        }
                    ),
                }
            )
            continue

        if parsed_result.step == "PLAN":
            print(f"🧠 PLAN: {parsed_result.content}")
            continue

        if parsed_result.step == "OUTPUT":
            print(f"🤖 OUTPUT: {parsed_result.content}")
            break

    print("\n\n")

# Chain Of Thought Prompting: The model is guided to break down its reasoning process into a series of steps before providing a final answer.
