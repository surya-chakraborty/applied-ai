import os
from venv import create
from dotenv import load_dotenv
from openai import APIConnectionError
from smolagents import OpenAIModel
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def create_model(model_id: str, max_tokens: int=8096):
    return OpenAIModel(
    model_id='nvidia/nemotron-3.5-super-vl:free',
    api_base="https://openrouter.ai/api/v1",
    api_key=API_KEY,
    max_tokens=max_tokens,
)

worker_model= create_model("worker_model")
manager_model= create_model("manager_model")

model = worker_model