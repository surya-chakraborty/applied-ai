import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
MODEL='nvidia/nemotron-3-embed-1b:free'

message="Kolkata is called the city of joy"

response = client.embeddings.create(
    model=MODEL,
    input=message
)

print("Vector Embeddings: ", response)
print(len(response.data[0].embedding))