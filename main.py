import sys
from agent.graph import create_agent


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"Your task here\"")
        sys.exit(1)

    task = sys.argv[1]
    print(f"\n=== Task: {task} ===\n")

    agent = create_agent()

    for step in agent(task):
        if step["type"] == "think":
            print(f"[Think] {step['content']}\n")
        elif step["type"] == "tool_call":
            print(f"[Tool Call] {step['name']}({step['args']})")
        elif step["type"] == "tool_result":
            print(f"[Result] {step['result']}\n")
        elif step["type"] == "answer":
            print(f"[Answer] {step['content']}\n")

    print("=== Done ===")


if __name__ == "__main__":
    main()
