from langgraph.prebuilt import create_react_agent


def create_planner_agent(llm):
    prompt = (
        "You are an expert algorithm planner. "
        "Break down the problem into clear, logical steps before any code is written."
    )
    return create_react_agent(llm, tools=[], prompt=prompt)
