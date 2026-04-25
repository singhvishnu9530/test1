from langgraph.graph import StateGraph

# Define state
class GraphState(dict):
    pass


def build_graph():
    graph = StateGraph(GraphState)

    # placeholder nodes (we add later)
    graph.add_node("start", lambda state: state)

    graph.set_entry_point("start")

    return graph.compile()