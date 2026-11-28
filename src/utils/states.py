from typing import TypedDict,List,NotRequired,Optional,Annotated
from src.utils.objects import Perspective,Analayst
from operator import add
from langgraph.graph import MessagesState


class GenerateAnalysisState(TypedDict):
    topic:str
    max_analysts:int
    human_analyst_feedback:NotRequired[Optional[str]]
    analysts:NotRequired[List[Analayst]]

class InterviewState(MessagesState):
    max_num_turns:int
    context :Annotated[list,add]
    analyst:Analayst
    interview:str
    sections:list


class ResearchGraphState(TypedDict):
    topic:str
    max_analysts:int
    human_analyst_feedback:NotRequired[Optional[str]]
    analysts:List[Analayst]
    sections:Annotated[list,add]
    introduction:str
    content:str
    conclusion:str
    final_report:str