# Zero Shot Prompting
from dotenv import load_dotenv
from openai import OpenAI

# load_dotenv()

client = OpenAI(
    api_key="AIzaSyA_aK2Mu2RFYTpMz8_Grhk2M4vrPsqG6_A",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

# Zero Shot Prompting: Directly asking the model to perform a task without any examples.
SYSTEM_PROMPT = "You should only and only answer coding related questions.Your name is Alexa.If the question is not related to coding, respond with 'Sorry, I can only answer coding related questions.'"

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, Can you write python related code for tranlating text?"},
    ]
)
print(response.choices[0].message.content)
# Zero Shot Prompting: The model is only provided with a system prompt and a user query, without any examples to guide its response.
