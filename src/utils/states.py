from typing import TypedDict,List,NotRequired,Optional,Annotated
from src.utils.objects import Perspective,Analayst
from operator import add


class GenerateAnalysisState(TypedDict):
    topic:str
    max_analysts:int
    human_analyst_feedback:NotRequired[Optional[str]]
    analysts:NotRequired[List[Analayst]]

class InterviewState(TypedDict):
    max_num_turns:int
    context :Annotated[list,add]
    analyst:Analayst
    interview:str
    sections:list
    messages:str