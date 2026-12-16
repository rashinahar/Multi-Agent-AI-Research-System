import streamlit as st
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔎",
    layout="wide",
)

st.title("🔎 Multi-Agent Research System")
st.caption("Search Agent → Reader Agent → Writer → Critic")

# ---------------------------------------------------------------------------
# Session state (keeps results visible after reruns / button clicks)
# ---------------------------------------------------------------------------
if "result" not in st.session_state:
    st.session_state.result = None
if "topic" not in st.session_state:
    st.session_state.topic = ""


def to_text(value) -> str:
    """Chain outputs may be a str or a message object; normalise to str."""
    return value if isinstance(value, str) else getattr(value, "content", str(value))


# ---------------------------------------------------------------------------
# Pipeline (same logic as pipeline.py, but reports progress to the UI)
# ---------------------------------------------------------------------------
def run_pipeline_with_ui(topic: str) -> dict:
    state = {}

    with st.status("Running research pipeline...", expanded=True) as status:
        # Step 1 - Search agent
        st.write("🔍 **Step 1/4** – Search agent is gathering information...")
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = to_text(search_result["messages"][-1].content)
        st.write("✅ Search complete")

        # Step 2 - Reader agent
        st.write("📖 **Step 2/4** – Reader agent is scraping top resources...")
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results: \n{state['search_results'][:800]}"
            )]
        })
        state["scraped_content"] = to_text(reader_result["messages"][-1].content)
        st.write("✅ Scraping complete")

        # Step 3 - Writer chain
        st.write("✍️ **Step 3/4** – Writer is drafting the report...")
        research_combined = (
            f"SEARCH RESULTS : \n{state['search_results']} \n\n"
            f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
        )
        state["report"] = to_text(writer_chain.invoke({
            "topic": topic,
            "research": research_combined,
        }))
        st.write("✅ Report drafted")

        # Step 4 - Critic chain
        st.write("🧐 **Step 4/4** – Critic is reviewing the report...")
        state["feedback"] = to_text(critic_chain.invoke({
            "report": state["report"],
        }))
        st.write("✅ Review complete")

        status.update(label="Pipeline complete!", state="complete", expanded=False)

    return state


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("About")
    st.markdown(
        """
        This app runs a 4-stage multi-agent workflow:

        1. **Search Agent** – finds recent, reliable sources
        2. **Reader Agent** – scrapes the most relevant page
        3. **Writer** – drafts a research report
        4. **Critic** – reviews the report and gives feedback
        """
    )
    if st.button("🗑️ Clear results", use_container_width=True):
        st.session_state.result = None
        st.session_state.topic = ""
        st.rerun()

# ---------------------------------------------------------------------------
# Input
# ---------------------------------------------------------------------------
with st.form("topic_form", clear_on_submit=False):
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Latest advances in solid-state batteries",
    )
    submitted = st.form_submit_button("🚀 Run research", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        try:
            st.session_state.result = run_pipeline_with_ui(topic.strip())
            st.session_state.topic = topic.strip()
        except Exception as e:
            st.session_state.result = None
            st.error(f"Something went wrong while running the pipeline: {e}")

# ---------------------------------------------------------------------------
# Results
# ---------------------------------------------------------------------------
result = st.session_state.result
if result:
    st.divider()
    st.subheader(f"Results for: {st.session_state.topic}")

    tab_report, tab_feedback, tab_search, tab_scraped = st.tabs(
        ["📄 Final Report", "🧐 Critic Feedback", "🔍 Search Results", "📖 Scraped Content"]
    )

    with tab_report:
        st.markdown(result["report"])
        st.download_button(
            "⬇️ Download report (.md)",
            data=result["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )

    with tab_feedback:
        st.markdown(result["feedback"])

    with tab_search:
        st.markdown(result["search_results"])

    with tab_scraped:
        st.markdown(result["scraped_content"])