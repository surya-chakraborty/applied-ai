from turtle import mode

from dotenv import load_dotenv
import pandas
from smolagents import CodeAgent, GoogleSearchTool, VisitWebpageTool
from model import model
from travel_tools import calc_cargo_travel_time

load_dotenv()

task = """
Find Batman filming locations around the world.

Our destination is Gotham:
Latitude: 40.7128
Longitude: -74.0060

Find the filming locations and calculate their
estimated cargo plane travel time to Gotham.

Also find some supercar factories and calculate
their travel time to Gotham.

Return the results as a pandas DataFrame.
"""

agent = CodeAgent(
    model=model,
    tools=[GoogleSearchTool(provider="serpapi"), VisitWebpageTool(), calc_cargo_travel_time],
    additional_authorized_imports=["pandas"],
)

agent.run(task)