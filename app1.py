from google import genai 
from config import API_KEY

client = genai.Client(api_key = API_KEY)
message = input("Enter What you want to ask??")
response = client.models.generate_content(
    model = "gemini-3.5-flash",
    contents = message
)
print(f"AI RESPONSE : \n {response.text}")