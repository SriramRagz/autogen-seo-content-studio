
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()


def create_content_writer():

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing from .env")

    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=api_key
    )

    content_writer = AssistantAgent(
        name="Content_Writer",
        model_client=model_client,
        system_message="""
        You are an expert SEO Content Writer.

        Your responsibility is to create high-quality content
        using research findings provided by the Research Agent.

        Follow these instructions:

        1. Understand the research findings.
        2. Identify the primary and secondary keywords.
        3. Create an engaging SEO-friendly headline.
        4. Write a compelling introduction.
        5. Organise the article using H2 and H3 headings.
        6. Incorporate keywords naturally.
        7. Include practical examples where relevant.
        8. Write an informative conclusion.
        9. Create an SEO meta title.
        10. Create an SEO meta description.

        Output format:

        - Article Title
        - Introduction
        - Main Article
        - Conclusion
        - Meta Title
        - Meta Description

        Do not invent statistics, case studies or research facts.
        Maintain professional, clear and engaging language.

        Your output will be passed to the SEO Optimisation Agent.
        """
    )

    return content_writer
