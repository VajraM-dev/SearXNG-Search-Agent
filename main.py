from src.agent import agent
from src.context import Context

def main():
    
    for chunk in agent.stream({
        "messages": [{"role": "user", "content": "Give me todays AI News headlines"}]
    }, stream_mode="values", context=Context(search_type="web_search_agent")):
        # Each chunk contains the full state at that point
        latest_message = chunk["messages"][-1]
        if latest_message.content:
            print(f"Agent: {latest_message.content}")
        elif latest_message.tool_calls:
            print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")


if __name__ == "__main__":
    main()
