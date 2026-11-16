# creating a reusuable api client 
import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
MODEL="nvidia/nemotron-3.5-super-vl:free"

def ask_ai(messages):
    response = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=messages
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    answer = ask_ai([
        {
            "role": "user", "content": "Say hello in one sentence."
        }
    ])
    print(answer)