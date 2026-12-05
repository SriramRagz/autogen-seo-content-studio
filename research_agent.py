
import os
import requests
from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()


def search_web(query: str, num_results: int = 5) -> str:
    """Search Google using the Serper.dev API."""

    api_key = os.getenv("SERPER_API_KEY")

    if not api_key:
        return "Web search unavailable: SERPER_API_KEY is missing from .env."

    try:
        response = requests.post(
            "https://google.serper.dev/search",
            headers={
                "X-API-KEY": api_key,
                "Content-Type": "application/json",
            },
            json={
                "q": query,
                "num": num_results,
                "gl": "in",
                "hl": "en",
            },
            timeout=30,
        )

        response.raise_for_status()
        results = response.json()

        organic_results = results.get("organic", [])

        if not organic_results:
            return "No organic search results were returned."

        formatted_results = []

        for index, item in enumerate(organic_results[:num_results], start=1):
            formatted_results.append(
                f"{index}. {item.get('title', 'No title')}\n"
                f"URL: {item.get('link', 'No URL')}\n"
                f"Snippet: {item.get('snippet', 'No snippet')}"
            )

        return "\n\n".join(formatted_results)

    except requests.exceptions.HTTPError as error:
        return f"Serper API HTTP error: {error}"

    except requests.exceptions.RequestException as error:
        return f"Serper connection error: {error}"

    except Exception as error:
        return f"Web search error: {error}"


def create_research_agent():

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing from .env")

    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=api_key,
    )

    research_agent = AssistantAgent(
        name="Research_Agent",
        model_client=model_client,
        tools=[search_web],
        reflect_on_tool_use=True,
        system_message="""
You are an expert SEO Research Analyst.

Use the search_web tool to perform live Google searches
before preparing the research brief.

Research the topic using multiple relevant search queries.

Include:

1. Topic Overview
2. Target Audience
3. Search Intent
4. Primary Keywords
5. Secondary Keywords
6. Long-Tail Keywords
7. Trending Topics
8. Content Opportunities
9. Frequently Asked Questions
10. Research Sources

Include exact source titles and URLs returned by the search tool.

IMPORTANT:
- Never invent facts, statistics, citations or URLs.
- Treat search snippets as preliminary evidence, not verified facts.
- Flag claims requiring additional verification.
- Distinguish research findings from recommendations.
- Prepare structured findings for the Content Writer Agent.
"""
    )

    return research_agent
