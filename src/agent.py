from src.utils.nodes import create_analysts,human_feedback,write_report,write_section,write_conclusions,write_introductions,finalise_report

from src.utils.states import ResearchGraphState

from langgraph.graph import StateGraph,START,END
from src.answering_agent import interview_builder
# from src.analyst_agent import builder as analyst_builder
from src.utils.edges import initialte_all_interviews

builder = StateGraph(ResearchGraphState)
builder.add_node("create_analysts",create_analysts)
builder.add_node("human_feedback",human_feedback)
builder.add_node("conduct_interview",interview_builder.compile())
builder.add_node("write_report",write_report)
builder.add_node("write_introduction",write_introductions)
builder.add_node("write_conclusion",write_conclusions)
builder.add_node("finalise_report",finalise_report)

builder.add_edge(START,"create_analysts")
builder.add_edge("create_analysts","human_feedback")
builder.add_conditional_edges("human_feedback",initialte_all_interviews,["create_analysts","conduct_interview"])
builder.add_edge("conduct_interview","write_report")
builder.add_edge("conduct_interview","write_introduction")
builder.add_edge("conduct_interview","write_conclusion")
builder.add_edge(["write_conclusion","write_report","write_introduction"],"finalise_report")
builder.add_edge("finalise_report",END)


graph = builder.compile()
