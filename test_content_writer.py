
import asyncio

from agents.research_agent import create_research_agent
from agents.content_writer import create_content_writer


async def main():

    topic = "Benefits of Generative AI in Recruitment"

    # Run Research Agent
    research_agent = create_research_agent()

    research_result = await research_agent.run(
        task=f"Research the topic: {topic}"
    )

    research_output = research_result.messages[-1].content

    print("\n========== RESEARCH COMPLETED ==========\n")

    # Run Content Writer Agent
    writer = create_content_writer()

    writer_result = await writer.run(
        task=f"""
        Create an SEO-friendly article using the
        following research findings.

        RESEARCH FINDINGS:
        {research_output}
        """
    )

    print("\n========== GENERATED SEO ARTICLE ==========\n")
    print(writer_result.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(main())
