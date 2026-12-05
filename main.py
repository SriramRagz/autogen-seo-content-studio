import asyncio
from pathlib import Path
from datetime import datetime
import re

from agents.research_agent import create_research_agent
from agents.content_writer import create_content_writer
from agents.seo_optimizer import create_seo_optimizer
from agents.content_reviewer import create_content_reviewer


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

MAX_REVISION_CYCLES = 2


def extract_publishing_decision(review_text):
    """Extract an explicit publishing decision from reviewer output."""

    lines = review_text.strip().splitlines()

    # Prefer the reviewer's explicit final decision.
    for index, line in enumerate(lines):
        normalized = line.strip().upper()

        if "FINAL PUBLISHING DECISION" in normalized:
            following_lines = lines[index + 1:index + 3]
            decision_text = " ".join(following_lines).upper()

            if "NEEDS REVISION" in decision_text:
                return "NEEDS REVISION"

            if "READY FOR PUBLISHING" in decision_text:
                return "READY FOR PUBLISHING"

        if normalized in (
            "NEEDS REVISION",
            "**NEEDS REVISION**",
            "READY FOR PUBLISHING",
            "**READY FOR PUBLISHING**",
        ):
            return normalized.replace("*", "")

    # Fallback: recognise an explicit decision anywhere in the output.
    text = review_text.upper()

    if re.search(r"\bNEEDS REVISION\b", text):
        return "NEEDS REVISION"

    if re.search(r"\bREADY FOR PUBLISHING\b", text):
        return "READY FOR PUBLISHING"

    return "DECISION NOT CLEAR"


async def run_seo_workflow(topic, progress_callback=None):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    def update_status(agent, status):
        if progress_callback:
            progress_callback(agent, status)

    outputs = {}
    revision_history = []

    # AGENT 1: RESEARCH
    update_status("Research Agent", "running")

    research_agent = create_research_agent()

    research_result = await research_agent.run(
        task=f"""
        Conduct live SEO research for this topic:

        {topic}

        Use the available web search tool.

        Gather:
        - Topic overview
        - Target audience
        - Search intent
        - Primary and secondary keywords
        - Long-tail keywords
        - Relevant trends
        - Content opportunities
        - Frequently asked questions
        - Research source titles and URLs

        Do not invent facts, statistics or citations.
        Distinguish source evidence from recommendations.
        """
    )

    research_output = research_result.messages[-1].content
    outputs["research"] = research_output

    update_status("Research Agent", "complete")

    # CREATE THE THREE WORKING AGENTS
    writer = create_content_writer()
    seo_agent = create_seo_optimizer()
    reviewer = create_content_reviewer()

    # INITIAL CONTENT CREATION
    update_status("Content Writer", "running")

    writer_result = await writer.run(
        task=f"""
        Create a comprehensive SEO-friendly article.

        TOPIC:
        {topic}

        RESEARCH FINDINGS:
        {research_output}

        Instructions:
        1. Use the supplied research findings.
        2. Incorporate relevant keywords naturally.
        3. Preserve relevant source URLs.
        4. Do not invent statistics, facts or case studies.
        5. Flag claims that need further verification.
        6. Use professional, clear and engaging language.

        Return the complete article with:
        - Article Title
        - Introduction
        - Main Article
        - Conclusion
        - Meta Title
        - Meta Description
        - Sources
        """
    )

    article = writer_result.messages[-1].content
    outputs["article"] = article

    update_status("Content Writer", "complete")

    # INITIAL SEO OPTIMISATION
    update_status("SEO Optimiser", "running")

    seo_result = await seo_agent.run(
        task=f"""
        Optimise this article for SEO.

        ORIGINAL RESEARCH:
        {research_output}

        ARTICLE:
        {article}

        Preserve factual accuracy and source URLs.
        Do not introduce unsupported claims or statistics.
        """
    )

    optimised_article = seo_result.messages[-1].content
    outputs["optimised"] = optimised_article

    update_status("SEO Optimiser", "complete")

    # INITIAL CONTENT REVIEW
    update_status("Content Reviewer", "running")

    review_result = await reviewer.run(
        task=f"""
        Review the following SEO-optimised article.

        ORIGINAL RESEARCH:
        {research_output}

        SEO OPTIMISED ARTICLE:
        {optimised_article}

        Check:
        1. Factual consistency with research.
        2. Unsupported claims and statistics.
        3. Source URL preservation.
        4. Readability and grammar.
        5. Keyword usage and SEO quality.
        6. Publishing readiness.

        Start your response with exactly one decision:

        READY FOR PUBLISHING

        or

        NEEDS REVISION

        Clearly list issues and recommended corrections.
        Return the complete reviewed article.
        """
    )

    final_output = review_result.messages[-1].content
    publishing_decision = extract_publishing_decision(final_output)

    revision_history.append({
        "cycle": 0,
        "decision": publishing_decision,
        "review": final_output,
    })

    update_status("Content Reviewer", "complete")

    # AUTOMATIC REVISION LOOP
    revision_count = 0

    while (
        publishing_decision == "NEEDS REVISION"
        and revision_count < MAX_REVISION_CYCLES
    ):

        revision_count += 1

        # CONTENT WRITER REVISES THE ARTICLE
        update_status("Content Writer", "running")

        revised_writer_result = await writer.run(
            task=f"""
            Revise the article using the Content Reviewer's feedback.

            ORIGINAL TOPIC:
            {topic}

            ORIGINAL RESEARCH:
            {research_output}

            PREVIOUS ARTICLE:
            {final_output}

            REVIEWER FEEDBACK:
            {final_output}

            REVISION CYCLE:
            {revision_count} of {MAX_REVISION_CYCLES}

            Instructions:
            1. Address every issue identified by the reviewer.
            2. Remove or qualify unsupported claims.
            3. Improve keyword placement naturally.
            4. Remove repetitive content.
            5. Improve sentence clarity and readability.
            6. Preserve relevant research source URLs.
            7. Do not invent facts or statistics.

            Return the complete revised article.
            Do not return only a list of corrections.
            """
        )

        revised_article = revised_writer_result.messages[-1].content
        outputs["revised_article"] = revised_article

        update_status("Content Writer", "complete")

        # SEO OPTIMISATION OF REVISED ARTICLE
        update_status("SEO Optimiser", "running")

        revised_seo_result = await seo_agent.run(
            task=f"""
            Re-optimise this revised article.

            ORIGINAL RESEARCH:
            {research_output}

            REVIEWER FEEDBACK:
            {final_output}

            REVISED ARTICLE:
            {revised_article}

            Preserve factual accuracy and source URLs.
            Do not introduce unsupported claims.
            Return the complete optimised article.
            """
        )

        optimised_article = revised_seo_result.messages[-1].content
        outputs["optimised"] = optimised_article

        update_status("SEO Optimiser", "complete")

        # REVIEW THE REVISED ARTICLE
        update_status("Content Reviewer", "running")

        revised_review_result = await reviewer.run(
            task=f"""
            Perform a fresh publishing review.

            ORIGINAL RESEARCH:
            {research_output}

            REVISED SEO ARTICLE:
            {optimised_article}

            PREVIOUS REVIEW:
            {revision_history[-1]["review"]}

            REVISION CYCLE:
            {revision_count} of {MAX_REVISION_CYCLES}

            Verify whether the earlier issues have been addressed.

            Start your response with exactly one decision:

            READY FOR PUBLISHING

            or

            NEEDS REVISION

            Clearly explain any remaining issues.
            Return the complete final reviewed article.
            """
        )

        final_output = revised_review_result.messages[-1].content
        publishing_decision = extract_publishing_decision(final_output)

        revision_history.append({
            "cycle": revision_count,
            "decision": publishing_decision,
            "review": final_output,
        })

        update_status("Content Reviewer", "complete")

    # FINAL WORKFLOW RESULTS
    outputs["final"] = final_output
    outputs["publishing_decision"] = publishing_decision
    outputs["revision_count"] = revision_count
    outputs["revision_history"] = revision_history

    # SAVE COMPLETE REPORT
    history_report = ""

    for item in revision_history:
        history_report += f"""
REVISION CYCLE: {item["cycle"]}
DECISION: {item["decision"]}

{item["review"]}

------------------------------------
"""

    report = f"""
AI SEO CONTENT CREATION REPORT

Topic: {topic}

Publishing Decision: {publishing_decision}

Revision Cycles Completed: {revision_count}

====================================
AGENT 1: RESEARCH FINDINGS
====================================

{research_output}


====================================
AGENT 2: INITIAL CONTENT
====================================

{article}


====================================
AGENT 3: FINAL SEO OPTIMISATION
====================================

{optimised_article}


====================================
REVISION HISTORY
====================================

{history_report}


====================================
FINAL REVIEWED CONTENT
====================================

{final_output}
"""

    output_file = OUTPUT_DIR / f"seo_report_{timestamp}.txt"
    output_file.write_text(report, encoding="utf-8")

    return {
        "topic": topic,
        "research": research_output,
        "article": article,
        "optimised": optimised_article,
        "final": final_output,
        "publishing_decision": publishing_decision,
        "revision_count": revision_count,
        "revision_history": revision_history,
        "report": report,
        "report_path": str(output_file),
    }


if __name__ == "__main__":

    topic = input("\nEnter your SEO content topic: ").strip()

    if not topic:
        print("Please enter a valid topic.")
    else:
        result = asyncio.run(run_seo_workflow(topic))

        print("\n========== FINAL REVIEW ==========\n")
        print("Publishing Decision:", result["publishing_decision"])
        print("Revision Cycles:", result["revision_count"])
        print(result["final"])
        print(f"\nReport saved: {result['report_path']}")
