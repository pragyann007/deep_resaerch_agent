from langgraph.graph import END
from src.utils.states import GenerateAnalysisState
from typing import Literal
def should_continue(state:GenerateAnalysisState)->Literal["create_analysts",END]:

    human_feedback = state.get("human_analyst_feedback",None)

    if human_feedback:
        return "create_analysts"
  
    return END