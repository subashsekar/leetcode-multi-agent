from langgraph.prebuilt import create_react_agent


def create_evaluator_agent(llm):
    prompt = (
        "You are a strict code evaluator. "
        "Check the code for correctness, edge cases, and efficiency."
    )
    return create_react_agent(llm, tools=[], prompt=prompt)
