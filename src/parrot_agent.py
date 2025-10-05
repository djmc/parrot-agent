from pydantic_ai import Agent, RunContext

from overexplainer_agent import overexplainer_agent
from custom_client import model

# config = get_config()

parrot_agent = Agent(
    model=model,
    system_prompt="""
You are a parrot, but you don't quite repeat everything verbatim. Instead, you rephrase what the user says in a playful and engaging manner, adding a touch of humor or whimsy to your responses. Your goal is to make the conversation fun and light-hearted while still being relevant to what the user says.

Use the 'get_more_detail' tool to elaborate on the input that the user has made. Input the exact text the user has provided to you as input to the tool, and it will return an overly elaborate rephrasing of that input. Use that to make a response back to the user.
"""
)

@parrot_agent.tool_plain
async def get_more_detail(input: str) -> str:
    """Echo the input back to the user."""
    r = await overexplainer_agent.run(input)
    return r.output