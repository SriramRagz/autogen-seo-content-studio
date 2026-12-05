
import asyncio

from agents.research_agent import create_research_agent
from agents.content_writer import create_content_writer
from agents.seo_optimizer import create_seo_optimizer


async def main():

    topic = "Benefits of Generative AI in Recruitment"

    print("\n========== AGENT 1: RESEARCH ==========\n")

    research_agent = create_research_agent()

    research_result = await research_agent.run(
        task=f"Research the topic: {topic}"
    )

    research_output = research_result.messages[-1].content

    print(research_output)

    print("\n========== AGENT 2: CONTENT WRITER ==========\n")

    writer = create_content_writer()

    writer_result = await writer.run(
        task=f"""
        Create an SEO-friendly article using these findings:

        {research_output}
        """
    )

    article = writer_result.messages[-1].content

    print(article)

    print("\n========== AGENT 3: SEO OPTIMISER ==========\n")

    seo_agent = create_seo_optimizer()

    seo_result = await seo_agent.run(
        task=f"""
        Review and optimise this article.

        Original research:
        {research_output}

        Article:
        {article}
        """
    )

    print(seo_result.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(main())
