import dotenv
dotenv.load_dotenv()

import logfire

import asyncio
import os
# from config import get_config

logfire.configure()
logfire.instrument_pydantic_ai()
logfire.instrument_httpx(capture_all=True)

from explainer_agent import explainer_agent
from parrot_agent import parrot_agent

async def main():
    # Config is automatically loaded from .env file
    # config = get_config()
    #print(f"Using model: {config.model_name}")
    # print(os.environ['AWS_BEARER_TOKEN_BEDROCK'])

    #async with explainer_agent.run_stream('how agent in pydantic ai') as result:  
    #        async for message in result.stream_text(delta=True):  
    #            print(message)

    await parrot_agent.to_cli()

    # try:
    #     result = await explainer_agent.run(
    #         f"Explain how to use the Pydantic AI library to accomplish creating an agent."
    #     )
    #     print("Agent response:")
    #     print(result.output)
    # except Exception as e:
    #     print(f"Error occurred: {e}")
    


if __name__ == "__main__":
    asyncio.run(main())