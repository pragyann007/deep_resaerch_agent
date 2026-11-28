from dotenv import load_dotenv
from src.utils.models import llm
load_dotenv()
from src.utils.objects import Analayst,Perspective
from src.utils.prompts import analyst_instructions,question_instruction
from src.utils.states import GenerateAnalysisState,InterviewState
from langchain.messages import SystemMessage,HumanMessage
from langgraph.types import interrupt
def create_analysts(state:GenerateAnalysisState):

    topic = state["topic"]    
    max_analysts = state["max_analysts"]
    human_analyts_feedback = state.get("human_analyst_feedback","")

    structured_llm = llm.with_structured_output(Perspective)

    system_message = analyst_instructions.format(topic=topic,human_analyst_feedback=human_analyts_feedback,max_analysts=max_analysts)

    analysts = structured_llm.invoke([SystemMessage(content=system_message),HumanMessage(content="Please do as saying generate the responses ")])

    return {"analysts":analysts.analysts}

# HITL
def human_feedback(state:GenerateAnalysisState):

    feedback = interrupt({
        "question":"Are these analysis okay to you ?",
        "analysts":[
           analyst.model_dump() if hasattr(analyst,"model_dump") else analyst for analyst in state.get("analysts",[])
        ],
        "instructions":"Give feedback if you wnat to give certain specific instructios and if you are okay with these things then simply enter continue/ok/go/resume"
    })

    if feedback is None :
        return {"human_analyst_feedback":None}
    if isinstance(feedback,str):
        feedback = feedback.strip()

        if feedback == "":
             return {"human_analyst_feedback":None}
        if feedback in {"continue","play","go","resume","ok"}:
             return {"human_analyst_feedback":None}
        return {"human_analyst_feedback":feedback}

    return {"human_analyst_feedback":None}
    


def generate_questions(state:InterviewState):

    analyst = state["analyst"]

    if isinstance(analyst,dict):
        analyst =Analayst.model_validate(analyst)

    messages = state["messages"]

    system_messages = question_instruction.format(goals = analyst.persona)

    question = llm.invoke([SystemMessage(system_messages),messages])

    return {"question":[question]}

