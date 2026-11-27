from src.utils.nodes import create_analysts
from src.utils.states import GenerateAnalysisState
from langgraph.graph import StateGraph,START,END

builder = StateGraph(GenerateAnalysisState)

builder.add_node("create_analysts",create_analysts)

builder.add_edge(START,"create_analysts")
builder.add_edge("create_analysts",END)

graph = builder.compile()