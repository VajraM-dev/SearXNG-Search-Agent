from langchain.tools import tool, ToolRuntime 
from src.context import Context
from src.get_allowed_sites import get_allowed_sites
from langchain_community.document_loaders import WebBaseLoader
from langchain_tavily import TavilySearch
import os

from dotenv import load_dotenv
load_dotenv()

os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY", "")

@tool
def search(query: str, runtime: ToolRuntime[Context]):
    """Perform a web search using TavilySearch tool."""
    tool = TavilySearch(
        max_results=runtime.context.num_results,
        topic=runtime.context.categories,
        search_depth="advanced"
    )

    result = tool.invoke({"query": query})

    return result

# @tool
# def specific_web_search(runtime: ToolRuntime[Context]) -> str:

#     """
#     Load documents from specific allowed websites based on the search type in context.
#     """

#     allowed_sites = get_allowed_sites(runtime.context.search_type)

#     loader_multiple_pages = WebBaseLoader(
#         allowed_sites
#     )
#     # loader_multiple_pages.default_parser = "xml"
#     docs = loader_multiple_pages.load()

#     return docs