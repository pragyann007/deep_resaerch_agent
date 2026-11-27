from typing import TypedDict,List,NotRequired,Optional
from src.utils.objects import Perspective,Analayst


class GenerateAnalysisState(TypedDict):
    topic:str
    max_analysts:int
    human_analyst_feedback:NotRequired[Optional[str]]
    analysts:NotRequired[List[Analayst]]