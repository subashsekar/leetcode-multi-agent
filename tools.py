# tools.py
import requests
from langchain_core.tools import tool


@tool
def get_leetcode_problem(slug: str) -> str:
    """Fetch LeetCode problem using public API (no login required)"""
    try:
        # Best public API for LeetCode
        url = f"https://leetcode-api-pied.vercel.app/problem/{slug}"
        response = requests.get(url, timeout=15)

        if response.status_code == 200:
            data = response.json()
            return f"""
Title: {data.get('title', slug)}
Difficulty: {data.get('difficulty', 'N/A')}
Description: {data.get('description', 'N/A')}

Examples:
{data.get('examples', 'No examples available')}

Constraints:
{data.get('constraints', 'N/A')}
"""
        return "Failed to fetch problem. Try again."
    except Exception as e:
        return f"Error: {str(e)}"
