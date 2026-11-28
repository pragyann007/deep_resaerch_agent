from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import END
from src.utils.states import GenerateAnalysisState,InterviewState,ResearchGraphState
from typing import Literal
from langgraph.types import Send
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

def initialte_all_interviews(state:ResearchGraphState):

    human_analyst_feedback = state.get("human_analyst_feedback",None)


    topic = state["topic"]

    if human_analyst_feedback:
        return "create_analysts"

    else :


        return [
            Send("conduct_interview",{
                "analyst":analyst,
                "messages":[HumanMessage(content=f"you said you wree writing an article on {topic}")]
            }) for analyst in state["analysts"]
        ]