from dotenv import load_dotenv

load_dotenv()

from graph import create_graph
from langchain_core.messages import HumanMessage

if __name__ == "__main__":
    app = create_graph()
    print("LeetCode Multi-Agent System Started!\n")

    while True:
        slug = input("Enter LeetCode problem slug (e.g. two-sum): ").strip()
        if slug.lower() in ["quit", "exit", ""]:
            break

        print(f"\nSolving: {slug} ...\n")

        inputs = {
            "messages": [HumanMessage(content=f"Teach me LeetCode problem: {slug}")]
        }

        for output in app.stream(inputs):
            for key, value in output.items():
                if key != "supervisor" and value.get("messages"):
                    msg = value["messages"][-1]
                    if hasattr(msg, "content") and msg.content:
                        print(f"\n=== {key.upper()} AGENT ===\n")
                        print(msg.content[:700] + "..." if len(msg.content) > 700 else msg.content)
