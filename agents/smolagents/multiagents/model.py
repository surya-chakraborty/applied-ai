import os
from dotenv import load_dotenv
from smolagents import OpenAIModel
load_dotenv()

model = OpenAIModel(
    model_id='nvidia/nemotron-3.5-super-vl:free',
    api_base="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    max_tokens=4096,
)