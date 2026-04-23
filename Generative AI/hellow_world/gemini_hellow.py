from google import genai

client = genai.Client(
    api_key="AIzaSyA_aK2Mu2RFYTpMz8_Grhk2M4vrPsqG6_A"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
)

print(response.text)
