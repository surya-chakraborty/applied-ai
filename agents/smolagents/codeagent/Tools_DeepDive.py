from dotenv import load_dotenv
from smolagents import load_tool, CodeAgent, Tool
from model import model

load_dotenv()
# Tools in smolagents : using @tool decorater in fuctions, using Tool subclass, Deafult Toolbox(DuckDuckGoSearchTool, PythonInterpreter, GoogleSearch etc.)
# Sharing a custom toll to Hugging Face Hub: using push_to_hub method
# tool_name.push_to_hub("{your_username}/party_theme_tool", token="<YOUR_HUGGINGFACEHUB_API_TOKEN>")


# Importing Tools from Hub
# image_generation_tool = load_tool(
#     'm-ric/text-to-image',
#     trust_remote_code=True
# )

# import a Hugging Face Space as a Tool

# image_generation_tool = Tool.from_space(
#     "black-forest-labs/FLUX.1-schnell",
#     name="image_generator",
#     description="Generate an image from a prompt"
# )

# agent = CodeAgent(tools=[image_generation_tool], model=model)
# agent.run(
#     "Improve this prompt, then generate an image of it.",
#     additional_args={'user_prompt': 'A grand superhero-themed party at Wayne Manor, with Alfred overseeing a luxurious gala'}
# )


# import a Langchain tool
from langchain_community.agent_toolkits.load_tools import load_tools

search_tool = Tool.from_langchain(load_tools(["serpapi"])[0])
agent = CodeAgent(tools=[search_tool], model=model)
agent.run("Search for luxury entertaintment idea for a superhero-themed event, such as performances and interactive experiences.")