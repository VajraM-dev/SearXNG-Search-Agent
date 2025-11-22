from src.agent import agent
from src.context import Context

def main():
    user_query = """
    # 🔍 AI News Search Instruction

    ## Objective
    Find and summarize the **latest artificial intelligence (AI) news** from credible sources published **within the past 7 days**.

    ## Search Intent
    Your task is to:
    1. Search the web for *recent* articles related to **AI, machine learning, generative AI, large language models, or related innovations**.
    2. Focus on **news, product releases, research advancements, policy updates, and major partnerships**.
    3. Exclude outdated, speculative, or promotional content.
    """

    for chunk in agent.stream({
        "messages": [{"role": "user", "content": user_query}]
    }, stream_mode="values", context=Context(categories="news", search_type="Market")):
        # Each chunk contains the full state at that point
        latest_message = chunk["messages"][-1]
        if latest_message.content:
            print(f"Agent: {latest_message.content}")
        elif latest_message.tool_calls:
            print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")


if __name__ == "__main__":
    main()
