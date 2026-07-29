from google import genai
from config import API_KEY

client = genai.Client(api_key = API_KEY)

print("--------" * 50)
print ("GEN AI MODEL")
print ("WRITE 'EXIT' TO STOP THE RESPONSE")
print ("*****" * 50)

while True:
    user_input = input("\n YOU: ")
    if user_input.lower() == "EXIT":
        print("\n SEE YOU AGAIN, FOR NOW BYE")
        break

    response = client.models.generate_content(
        model = "gemini-3.5-flash",
        contents = user_input
    )

    print(response.text)