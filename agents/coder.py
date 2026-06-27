from langgraph.prebuilt import create_react_agent


def create_coder_agent(llm):
    prompt = (
        "You are a senior Python developer. "
        "Write clean, efficient, well-commented code for the problem based on the plan."
    )
    return create_react_agent(llm, tools=[], prompt=prompt)
