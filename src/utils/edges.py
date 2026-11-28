from langchain_core.messages import AIMessage
from langgraph.graph import END
from src.utils.states import GenerateAnalysisState,InterviewState
from typing import Literal
def should_continue(state:GenerateAnalysisState)->Literal["create_analysts",END]:

    human_feedback = state.get("human_analyst_feedback",None)

    if human_feedback:
        return "create_analysts"
  
    return END


def route_message(state:InterviewState,name:str = "expert"):

    messages = state["messages"]
    max_num_turn = state.get("max_num_turns",2)

    num_expert_response = len([m for m in messages if isinstance(m,AIMessage) and m.name == "expert"])

    if num_expert_response > max_num_turn:
        return 'save_interview' 
    else:
        return "ask_questions"