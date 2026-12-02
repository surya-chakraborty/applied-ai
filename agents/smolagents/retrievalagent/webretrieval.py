from smolagents import CodeAgent, DuckDuckGoSearchTool
from model import model

search_tool = DuckDuckGoSearchTool()

agent = CodeAgent(tools=[search_tool], model=model)
agent.run("Search for luxury superhero-themed party ideas, including decorations, entertainment, and catering.")