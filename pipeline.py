from agents import build_reader_agent, build_search_agent
from agents import writer_chain, critic_chain

# Research Pipeline
def run_research_pipeline(topic: str) -> dict:

    # State Dictionary
    state = {}

    # Step 1 - Search Agent
    search_agent = build_search_agent()

    # Search Agent Invocation
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    # Store Search Results
    state["search_results"] = str(
        search_result["messages"][-1].content
    )

    # Step 2 - Reader Agent
    reader_agent = build_reader_agent()

    # Reader Agent Invocation
    reader_result = reader_agent.invoke({
        "messages": [
            ("user",
             f"Based on the following search results about '{topic}', "
             f"pick the most relevant URL and scrape it for deeper content.\n\n"
             f"Search Results:\n{state['search_results'][:1000]}"
            )
        ]
    })

    # Store Scraped Content
    state["scraped_content"] = str(
        reader_result["messages"][-1].content
    )

    # Combine Research Data
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    # Step 3 - Writer Chain
    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    # Step 4 - Critic Chain
    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    # Return Final State
    return state