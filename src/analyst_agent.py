from src.utils.nodes import create_analysts,human_feedback
from src.utils.states import GenerateAnalysisState
from langgraph.graph import StateGraph,START,END
from src.utils.edges import should_continue
from src.answering_agent import question_answer_graph
builder = StateGraph(GenerateAnalysisState)

builder.add_node("create_analysts",create_analysts)
builder.add_node("human_feedback",human_feedback)

builder.add_node("answer_agent")

builder.add_edge(START,"create_analysts")
builder.add_edge("create_analysts","human_feedback")
builder.add_conditional_edges("human_feedback",should_continue,["create_analysts",END])
builder.add_conditional_edges(END,)



graph = builder.compile()