from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

name = input("What is your name? ")
query = input("Ask something: ")

prompt = f"My name is {name}. the user asks: {query}"
token_count = client.models.count_tokens(
    model="gemini-3.6-flash",
    contents=prompt
) 
print("Input tokens:", token_count.total_tokens)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

print(response.text)

print("Input tokens:", response.usage_metadata.prompt_token_count)
print("Output tokens:", response.usage_metadata.candidates_token_count)
print("Total tokens:", response.usage_metadata.total_token_count)