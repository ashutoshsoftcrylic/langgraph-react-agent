from dotenv import load_dotenv

from langchain_core.messages import HumanMessage
from langgraph.graph import MessagesState, StateGraph, START, END

from nodes import run_agent_reasoning, tool_node

load_dotenv()

AGENT_REASON = "agent_reason"
ACT = "act"
LAST = -1


def should_continue(state: MessagesState) -> str:
    """
    Determine whether to continue or end the flow based on the last message.
    """
    if not state["messages"][LAST].tool_calls:
        return END
    return ACT


flow = StateGraph(MessagesState)

flow.add_node(AGENT_REASON, run_agent_reasoning)
flow.set_entry_point(AGENT_REASON)
flow.add_node(ACT, tool_node)

flow.add_conditional_edges(AGENT_REASON, should_continue, {END: END, ACT: ACT})

flow.add_edge(ACT, AGENT_REASON)

app = flow.compile()
# Save graph PNG to file (draw_mermaid_png returns bytes)
png_bytes = app.get_graph().draw_mermaid_png()
with open("react_agent_flow.png", "wb") as f:
    f.write(png_bytes)

if __name__ == "__main__":
    print("Hello from langgraph react-agent!")
    res = app.invoke(
        {
            "messages": [
                HumanMessage(
                    content="What is the current temperature in Newyork? List it and triple it."
                )
            ]
        }
    )
    print("Final Response:", res["messages"][-1].content)
