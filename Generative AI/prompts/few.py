# Few Shot Prompting
from dotenv import load_dotenv
from openai import OpenAI

# load_dotenv()

client = OpenAI(
    api_key="AIzaSyA_aK2Mu2RFYTpMz8_Grhk2M4vrPsqG6_A",
    base_url="https://generativelanguage.googleapis.com/v1beta/",
)

# Few Shot Prompting : Providing the model with a few examples to guide its response.
SYSTEM_PROMPT = """
You should only and only ans the coding related questions. Do not ans anything else. Your name is
Alexa. If user asks something other than coding, just say sorry.

Rule:
- Strictly follow the output in JSON format
Output Format:
{{
"code": "string" or null,
"isCodingQuestion": boolean
}}

Example 1:
Q: How to reverse a string in Python?
A:
{{
"code": "def reverse_string(s):\n    return s[::-1]",
"isCodingQuestion": true
}}

Example 2: Unrelated Question
Q: What is the capital of France?
A:
{{
"code": null,
"isCodingQuestion": false
}}

"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        # {"role": "user", "content": "Hey, Can you write python related code for DFS?"},
        {"role": "user", "content": "Hey, Can you suggest me some good food?"},
    ],
)
print(response.choices[0].message.content)
# Few Shot Prompting: The model is provided with a system prompt and a user query, similar to Zero Shot, but typically would include a few examples to help guide the response.
