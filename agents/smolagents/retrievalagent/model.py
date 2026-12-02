import os
from dotenv import load_dotenv
from smolagents import OpenAIModel

load_dotenv()

model = OpenAIModel(
    model_id="nvidia/nemotron-3-ultra-550b-a55b:free",
    api_base="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)