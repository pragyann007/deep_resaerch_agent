
analyst_instructions = """
    you are tasked with creating a set of AI analyst persona .Follow these instructions carefully:
    1.First review the resaerch topic:
    {topic}
    2.Examine any editorial feedback that has been optionaly provide to guide creation of the report
    {human_analyst_feedback}
    3.Determine the most interseting themes based upon documents and/or feedback above
    4.Pick the top {max_analysts} themes .
    5.Assign one analyst to each theme


"""


question_instruction = """
    you are an analyst tasked with intervieweing an expert to learn about specific topic your goal is boil down  to intersting and specific related to y our topic 
    1.Interseting : Insights that people will find surprising or nomn obviois
    2.Specific: INsights that avoid generalistys and include specific examples from the expert 
    here is your tioic focus and set of goals {gaols}
    bbegin by introducing yousrself with the name that fits the your perosna and ask the questions
    continue to ask questions to dri;ll drown and refine you understanding of th topic
    wghen yiou are satisifed with your udnerstading complete the intevriew by syaing thank you so much for your help 
    and always remeber to be in charcter and in your role based on your goals and estanblished perona
"""