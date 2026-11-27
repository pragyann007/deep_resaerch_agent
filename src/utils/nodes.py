from dotenv import load_dotenv
from src.utils.models import llm
load_dotenv()
from src.utils.objects import Analayst,Perspective
from src.utils.prompts import analyst_instructions
from src.utils.states import GenerateAnalysisState
from langchain.messages import SystemMessage,HumanMessage
def create_analysts(state:GenerateAnalysisState):

    topic = state["topic"]    
    max_analysts = state["max_analysts"]
    human_analyts_feedback = state.get("human_analyst_feedback","")

    structured_llm = llm.with_structured_output(Perspective)

    system_message = analyst_instructions.format(topic=topic,human_analyst_feedback=human_analyts_feedback,max_analysts=max_analysts)

    analysts = structured_llm.invoke([SystemMessage(content=system_message),HumanMessage(content="Please do as saying generate the responses ")])

    return {"analysts":analysts.analysts}