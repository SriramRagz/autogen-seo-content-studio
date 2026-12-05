
import asyncio
from agents.research_agent import create_research_agent


async def main():

    agent = create_research_agent()

    result = await agent.run(
        task="Research the topic: Benefits of Generative AI in Recruitment"
    )

    print("\n========== RESEARCH OUTPUT ==========\n")
    print(result.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(main())
