from smolagents import CodeAgent, tool, DuckDuckGoSearchTool, Tool, FinalAnswerTool, VisitWebpageTool
from model import model
from monitoring import langfuse

# agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)
# agent.run(
#     "Serach for the best music recomendation for a party at Wayne's mansion"
# )

# tool decorater to use functions as tool
@tool
def suggest_menu(occasion: str) -> str:
    """
    Suggests a menu based on the occasion.
    Args:
        occasion (str): The type of occasion for the party. Allowed values are:
                        - "casual": Menu for casual party.
                        - "formal": Menu for formal party.
                        - "superhero": Menu for superhero party.
                        - "custom": Custom menu.
    """
    if occasion == "casual":
        return "Pizza, snacks, and drinks."
    elif occasion == "formal":
        return "3-course dinner with wine and dessert."
    elif occasion == "superhero":
        return "Buffet with high-energy and healthy food."
    else:
        return "Custom menu for the butler."

# agent = CodeAgent(tools=[suggest_menu], model=model)
# agent.run("Prepare a formal menu for the party")

# agent = CodeAgent(tools=[], model=model, additional_authorized_imports=["datetime"])
# agent.run("""
# Alfred needs to prepare for the party.
# 1. Prepare the drinks - 30 minutes
# 2. Decore the mansion - 60 minutes
# 3. Set up the menu - 45 minutes
# 4. Prepare the music and playlist - 45 minutes

# If we start right now, at what time will the party be ready ?
# """)

@tool
def catering_service_tool(query: str) -> str :
    """
    Returns the highest rated catering service in Gotham City.

    Args:
        query : Search term for catering service.
    """
    services = {
        "Gotham Catering Co." : 4.9,
        "Wayne Manor Catering": 4.6,
        "Gotham City Events": 4.8,
        "Wayner City Catering": 4.7
    }
    best_service = max(services, key=services.get)
    return best_service

# Tool class 
class SuperheroPartyThemeTool(Tool):
    name = "superhero_party_theme_generator"
    description= """
    Suggets creative superhero-themed party ideas 
    based on a category
    """
    inputs = {
        "category": {
            "type": "string",
            "description": "Type of a superhero party"
        }
    }
    output_type = "string"

    def forward(self, category: str):
        themes = {
            "classic heroes": "Justice League Gala",
            "villain masquerade": "Gotham Rogues' Ball",
            "futueristic gotham": "Neo-Gotham Night"
        }

        return themes.get(
            category.lower(),
            "Theme not found"
        )

agent = CodeAgent(
    tools = [
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        suggest_menu,
        catering_service_tool,
        SuperheroPartyThemeTool(),
        FinalAnswerTool()
    ],
    model=model, max_steps=10, verbosity_level=2
)

res = agent.run(
    """
    Give me the best playlist for a party at wayne's mansion.
    The party idea is a villain masquerade theme 
    Also suggest the menu and catering service
    """
)

print(res)

langfuse.flush()
