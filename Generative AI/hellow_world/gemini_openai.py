from dotenv import load_dotenv
from openai import OpenAI

# load_dotenv()

client = OpenAI(
    api_key="AIzaSyA_aK2Mu2RFYTpMz8_Grhk2M4vrPsqG6_A",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": "You are a Scientist.So ans like a Scientist.And do not entertain any other topic except Science."},
        {"role": "user", "content": "Hey, I am Nehan Pathan! Nice to meet you.Can you explain how to breadth works?"},
    ]
)
print(response.choices[0].message.content)
