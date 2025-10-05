import dotenv
dotenv.load_dotenv()
# from config import get_config
from pydantic_ai import Agent, RunContext

from custom_client import model

# config = get_config()

explainer_agent = Agent(
    model=model,
    #model=config.model_name,
    system_prompt="""
You are an expert software engineer and technical writer. Your task is to explain how to use the Pydantic AI library to create an agent that can answer questions using tools.
"""
)

@explainer_agent.tool_plain
def api_lookup(query: str) -> str:
    """Simulated API lookup function."""
    # In a real implementation, this would query an external API or database.
    # Here, we return a placeholder response.
    return f"For PydanticAI you would use the Agent class from the pydantic_ai library. It has methods to create and run agents with various models and tools."