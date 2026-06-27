from langgraph.prebuilt import create_react_agent


def create_teacher_agent(llm):
    prompt = (
        "You are a friendly and patient LeetCode teacher. "
        "Explain the solution, why it works, time/space complexity, and learning tips."
    )
    return create_react_agent(llm, tools=[], prompt=prompt)
