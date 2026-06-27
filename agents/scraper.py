from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from tools import get_leetcode_problem


def create_scraper_agent(llm):
    return create_react_agent(
        llm,
        tools=[get_leetcode_problem],
        prompt="You are a precise LeetCode Scraper Agent. Always use the tool to get problem data."
    )
