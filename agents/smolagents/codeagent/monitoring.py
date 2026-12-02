from dotenv import load_dotenv
from langfuse import get_client

from openinference.instrumentation.smolagents import (
    SmolagentsInstrumentor
)

load_dotenv()

langfuse = get_client()

if langfuse.auth_check():
    print("Langfuse connected successfully!")
else:
    print("Authentication failed")

# It instruments smolagents so its execution can be captured as OpenTelemetry traces.
SmolagentsInstrumentor().instrument()
