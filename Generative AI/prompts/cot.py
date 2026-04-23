# Chain Of Thought Prompting
from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI()

# Chain Of Thought Prompting: Encouraging the model to think through a problem step-by-step before arriving at a final answer.
SYSTEM_PROMPT = """
You're an expert AI Assistant in resolving user queries using chain of thought
You work on START, PLAN and OUPUT steps.
You need to first PLAN what needs to be done. The PLAN can be multiple steps.
Once you think enough PLAN has been done, finally you can give an OUTPUT.

Rules:
- Strictly Follow the given JSON output format
- Only run one step at a time.
- The sequence of steps is START (where user gives an input), PLAN (where you plan the steps to solve the query) and OUTPUT (where you give the final answer).

Output JSON Format:
{
"step": "START" or "PLAN" or "OUTPUT",
"content": "string"
}

Example:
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

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

user_query = input("👉🏻 ")
message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=message_history,
    )
    raw_result = response.choices[0].message.content
    message_history.append({"role": "assistant", "content": raw_result})

    parsed_result = json.loads(raw_result)

    if parsed_result["step"] == "START":
        print(f"🔥 START: {parsed_result['content']}")
        continue
    elif parsed_result["step"] == "PLAN":
        print(f"🧠 PLAN: {parsed_result['content']}")
        continue
    elif parsed_result["step"] == "OUTPUT":
        print(f"🤖 OUTPUT: {parsed_result['content']}")
        break

print("\n\n")

# Chain Of Thought Prompting: The model is guided to break down its reasoning process into a series of steps before providing a final answer.
