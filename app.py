import asyncio
from pathlib import Path

import streamlit as st

from main import run_seo_workflow


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SEO Content Studio",
    page_icon="✍️",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: 700;
    margin-bottom: 5px;
}
.subtitle {
    color: #888888;
    font-size: 15px;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_publishing_decision(result):

    decision = result.get("publishing_decision")

    if decision:
        return decision.upper()

    final_text = result.get("final", "").upper()

    if "NEEDS REVISION" in final_text:
        return "NEEDS REVISION"

    if "READY FOR PUBLISHING" in final_text:
        return "READY FOR PUBLISHING"

    return "DECISION NOT CLEAR"


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">SEO Content Studio</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered content creation using four specialised AutoGen agents'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("About the application")

    st.write(
        "SEO Content Studio automates content creation "
        "using four specialised AI agents."
    )

    st.markdown("""
    **Technology Stack**
    - Microsoft AutoGen
    - OpenAI
    - Serper.dev
    - Python
    - Streamlit
    """)

    st.divider()

    st.caption("Four-agent sequential workflow")

    st.caption("Automatic revision cycles: Maximum 2")


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

st.subheader("Create SEO Content")

topic = st.text_area(
    "Enter your content topic",
    placeholder="Example: Benefits of Generative AI in Recruitment",
    height=100
)

generate = st.button(
    "Generate SEO Content",
    type="primary",
    use_container_width=True
)


# --------------------------------------------------
# AGENT DEFINITIONS
# --------------------------------------------------

agent_names = [
    "Research Agent",
    "Content Writer",
    "SEO Optimiser",
    "Content Reviewer"
]


# --------------------------------------------------
# WORKFLOW EXECUTION
# --------------------------------------------------

if generate:

    if not topic.strip():

        st.warning("Please enter a topic before generating content.")

    else:

        st.divider()

        st.subheader("Agent Execution Progress")

        status_box = st.status(
            "Starting the SEO content workflow...",
            expanded=True
        )

        progress_bar = st.progress(0)

        agent_progress = {
            name: "Waiting" for name in agent_names
        }

        def update_progress(agent, status):

            agent_progress[agent] = status

            completed = sum(
                1 for value in agent_progress.values()
                if value == "complete"
            )

            progress_bar.progress(
                completed / len(agent_names)
            )

            status_box.write(
                f"{'✓' if status == 'complete' else '⏳'} "
                f"**{agent}:** {status.title()}"
            )

        try:

            with st.spinner("AI agents are working..."):

                result = asyncio.run(
                    run_seo_workflow(
                        topic.strip(),
                        progress_callback=update_progress
                    )
                )

            # ------------------------------------------
            # WORKFLOW COMPLETION
            # ------------------------------------------

            status_box.update(
                label="All four agents completed execution.",
                state="complete",
                expanded=False
            )

            # ------------------------------------------
            # PUBLISHING DECISION
            # ------------------------------------------

            decision = get_publishing_decision(result)

            st.divider()

            st.subheader("Publishing Quality Gate")

            if decision == "READY FOR PUBLISHING":

                st.success(
                    "READY FOR PUBLISHING — "
                    "The Content Reviewer approved the article."
                )

            elif decision == "NEEDS REVISION":

                st.warning(
                    "NEEDS REVISION — "
                    "Please address the reviewer's feedback "
                    "before publishing."
                )

            else:

                st.info(
                    "DECISION NOT CLEAR — "
                    "Review the final output before publishing."
                )

            # ------------------------------------------
            # REVISION METRICS
            # ------------------------------------------

            revision_count = result.get("revision_count", 0)

            st.divider()

            st.subheader("Automatic Revision Summary")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Revision Cycles",
                    f"{revision_count} / 2"
                )

            with col2:
                st.metric(
                    "Review Attempts",
                    revision_count + 1
                )

            with col3:
                st.metric(
                    "Final Decision",
                    decision
                )

            # ------------------------------------------
            # REVISION HISTORY
            # ------------------------------------------

            revision_history = result.get(
                "revision_history", []
            )

            if revision_history:

                st.divider()

                st.subheader("Review History")

                for item in revision_history:

                    cycle = item.get("cycle", 0)
                    cycle_decision = item.get(
                        "decision",
                        "DECISION NOT CLEAR"
                    )

                    if cycle == 0:
                        label = "Initial Review"
                    else:
                        label = f"Revision Cycle {cycle}"

                    with st.expander(
                        f"{label} — {cycle_decision}",
                        expanded=False
                    ):

                        st.markdown(
                            item.get("review", "No review available.")
                        )

            # ------------------------------------------
            # FINAL REVIEWED CONTENT
            # ------------------------------------------

            st.divider()

            st.subheader("Final Reviewed Content")

            st.markdown(result["final"])

            # ------------------------------------------
            # DOWNLOAD OPTIONS
            # ------------------------------------------

            st.divider()

            st.subheader("Download Your Report")

            report_path = Path(result["report_path"])

            st.download_button(
                label="Download Complete SEO Report",
                data=report_path.read_text(encoding="utf-8"),
                file_name=report_path.name,
                mime="text/plain",
                use_container_width=True
            )

            st.download_button(
                label="Download Final Reviewed Article",
                data=result["final"],
                file_name="final_seo_article.md",
                mime="text/markdown",
                use_container_width=True
            )

            st.caption(
                f"Complete report also saved locally at: "
                f"{result['report_path']}"
            )

        except Exception as error:

            status_box.update(
                label="Workflow encountered an error",
                state="error",
                expanded=True
            )

            st.error(f"Error: {error}")

            st.exception(error)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SEO Content Studio | Powered by Microsoft AutoGen and OpenAI"
)

