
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