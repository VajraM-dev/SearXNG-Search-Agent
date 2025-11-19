from langchain.tools import tool, ToolRuntime 
from langchain_community.utilities import SearxSearchWrapper
from src.context import Context
import os
from dotenv import load_dotenv

load_dotenv()

searxng_client = SearxSearchWrapper(searx_host=os.getenv("SEARXNG_HOST"))

@tool
def search(query: str, runtime: ToolRuntime[Context]) -> str:
    """Search for information on the web."""

    if runtime.context.search_type == "web_search_agent":
        result = searxng_client.run(
            f"User Query: {query}",
            num_results=runtime.context.num_results,
            categories="general"
        )
    else:
        result = searxng_client.run(
            f"User Query: {query} Todays Date: {runtime.context.todays_date}",
            num_results=runtime.context.num_results,
            categories="news"
        )

    return result

# result = searxng_client.run(
#         "what is chatgpt",
#         num_results=5
#     )

# print(result)