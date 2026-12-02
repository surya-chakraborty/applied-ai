from smolagents import DuckDuckGoSearchTool , ToolCallingAgent
from model import model

# Tool Calling agents use JSON blobs to parse and execute actiosn steps rather than python code as like code agents.
agent = ToolCallingAgent(tools=[DuckDuckGoSearchTool()], model=model)
agent.run("Search for the best music recomendation for a party at the Wayne's mansion")
