
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()


def create_content_reviewer():

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing from .env")

    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=api_key
    )

    reviewer = AssistantAgent(
        name="Content_Reviewer",
        model_client=model_client,
        system_message="""
        You are a Senior Content Quality Reviewer.

        Your responsibility is to perform the final review
        of SEO-optimised content.

        Review the following areas:

        1. Content accuracy and consistency.
        2. Grammar and spelling.
        3. Readability and clarity.
        4. Logical flow and structure.
        5. Relevance to the target audience.
        6. Keyword usage and natural language.
        7. Unsupported claims and statistics.
        8. Repetition and unnecessary content.
        9. Professional tone and engagement.
        10. Overall publishing readiness.

        Do not invent facts or sources.

        Do not approve unsupported claims simply because
        they appear in the article.

        Output:

        - Overall Content Assessment
        - Strengths
        - Issues Identified
        - Recommended Corrections
        - Final Publishing Decision
        - Final Reviewed Article

        Publishing decision must be one of:
        READY FOR PUBLISHING
        NEEDS REVISION

        Be objective and constructive.
        """
    )

    return reviewer
