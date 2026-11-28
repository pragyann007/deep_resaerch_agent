from dotenv import load_dotenv
from src.utils.models import llm
load_dotenv()
from src.utils.objects import Analayst,Perspective,SearchQuery
from src.utils.prompts import intro_conclusion_instructions,analyst_instructions,question_instruction,search_instructions,answer_instructions,report_writer_instructions,section_writer_instructions
from src.utils.states import GenerateAnalysisState,InterviewState,ResearchGraphState
from langchain.messages import SystemMessage,HumanMessage
from langgraph.types import interrupt
from langchain_tavily import TavilySearch
# import get buffer string
from langchain_core.messages import get_buffer_string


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

    question = llm.invoke([SystemMessage(content = system_messages),messages])

    return {"question":[question]}


def search_web1(state:InterviewState):



    structured_llm = llm.with_structured_output(SearchQuery)

    system_instructions  = SystemMessage(content=search_instructions)

    search_query = structured_llm.invoke([system_instructions,state["messages"]])

    tavily_search = TavilySearch(max_results = 3)

    data = tavily_search.invoke({"query":search_query.search_query})

    serach_docs = data.get("results",data)

    formated_search_docs  = [
        f'<Document href = "{doc["url"]}"/> \n {doc["content"]} \n </Documents> ' for doc in serach_docs 
    ]


    return {"context":[formated_search_docs]}

def search_web2(state:InterviewState):



    structured_llm = llm.with_structured_output(SearchQuery)

    system_instructions  = SystemMessage(content=search_instructions)

    search_query = structured_llm.invoke([system_instructions,state["messages"]])

    tavily_search = TavilySearch(max_results = 3)

    data = tavily_search.invoke({"query":search_query.search_query})

    serach_docs = data.get("results",data)

    formated_search_docs  = [
        f'<Document href = "{doc["url"]}"/> \n {doc["content"]} \n </Documents> ' for doc in serach_docs 
    ]


    return {"context":[formated_search_docs]}



def generate_answer(state:InterviewState):
    analyst = state["analyst"]
    messages = state["messages"]
    context = state["context"]

    system_instructions = answer_instructions.format(goals=analyst.persona,context=context)

    answers = llm.invoke([SystemMessage(content=system_instructions),messages])

    answers.name = "expert"

    return {"messages":[answers]}


def save_interview(state:InterviewState):
    message  = state["messages"]


    interview = get_buffer_string(messages=message)

    return {"interview":interview}


def write_section(state:InterviewState):
    interview = state["interview"]
    context = state["context"]
    analyst = state["analyst"]

    if isinstance(analyst,dict):
        analyst = Analayst.model_validate(analyst)

    system_message = section_writer_instructions.format(focus=analyst.description)
    human_message = HumanMessage(content=f"Write the section with help of these contexts {context}")
    system_message = SystemMessage(content=system_message)

    sections = llm.invoke([system_message,human_message])

    return {"sections":[sections.content]}


def write_report(state:ResearchGraphState):
    sections = state["sections"]
    topics = state["topic"]

    formated_sections = "\n\n".join([f"{section}" for section in sections])

    instructions = report_writer_instructions.format(topic=topics,context=formated_sections)

    report = llm.invoke([SystemMessage(content=instructions),HumanMessage(content=f"write the report based on system instructins ")])

    return {"content":report.content}


def write_introductions(state:ResearchGraphState):
    sections = state["sections"]
    topic = state["topic"]

    formated_sections ="\n\n".join([f"{section}" for section in sections])

    instructions = intro_conclusion_instructions.format(topic=topic,formatted_str_section=formated_sections)

    intro = llm.invoke([SystemMessage(content=instructions),HumanMessage(content='Write the report introduction')])

    return {"introduction":intro.content}


def write_conclusions(state:ResearchGraphState):
    sections = state["sections"]
    topic = state["topic"]

    formated_sections ="\n\n".join([f"{section}" for section in sections])

    instructions = intro_conclusion_instructions.format(topic=topic,formatted_str_section=formated_sections)

    conclusion = llm.invoke([SystemMessage(content=instructions),HumanMessage(content='Write the report conclusions')])

    return {"conclusion":conclusion.content}


def finalise_report (state:ResearchGraphState):
    content = state["content"]


    if content.startswith("## Insights"):
        content = content.strip("## Insights")

    if "## Sources" in content:
        try:
            content,sources = content.split("## Sources")
        except:
            sources = None
    else:
        sources = None

    final_report = state["introduction"] + "\n---\n" + content + "\n--\n" + state["conclusion"]

    if sources is not None:
        final_report+=sources
    return {"final_report":final_report}
    