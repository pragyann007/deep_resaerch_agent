from src.utils.nodes import generate_questions,generate_answer,search_web1,search_web2,save_interview,write_section
from src.utils.edges import route_message
from src.utils.states import InterviewState
from langgraph.graph import StateGraph,START,END

interview_builder  = StateGraph(InterviewState)

# adding nodes
interview_builder.add_node("ask_questions",generate_questions)
interview_builder.add_node("search_web1",search_web1)
interview_builder.add_node("search_web2",search_web2)
interview_builder.add_node("answer_question",generate_answer)
interview_builder.add_node("save_interview",save_interview)
interview_builder.add_node("write_section",write_section)

# flow/edges

interview_builder.add_edge(START,"ask_questions")
interview_builder.add_edge("ask_questions","search_web1")
interview_builder.add_edge("ask_questions","search_web2")
interview_builder.add_edge("search_web1","answer_question")
interview_builder.add_edge("search_web2","answer_question")
interview_builder.add_conditional_edges("answer_question",route_message,["ask_questions","save_interview"])
interview_builder.add_edge("save_interview","write_section")
interview_builder.add_edge("write_section",END)


# graph
question_answer_graph = interview_builder.compile()
