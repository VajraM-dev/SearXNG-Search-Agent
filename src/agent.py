from langchain.agents import create_agent
from src.llm_config import llm as model
from src.tools import search
from src.agent_middleware import handle_tool_errors
from src.response_format import SearchResponse
from langchain.agents.structured_output import ToolStrategy
from langchain.agents.structured_output import ProviderStrategy
from src.context import Context
from src.prompt_loader import load_prompt_template
from langchain.agents.middleware import dynamic_prompt, ModelRequest


@dynamic_prompt
def search_prompt(request: ModelRequest) -> str:
    """Generate system prompt based on user role."""
    return load_prompt_template(prompt_location=request.runtime.context.search_type) 

agent = create_agent(
    model, 
    tools=[search],
    middleware=[search_prompt, handle_tool_errors],
    # response_format=ProviderStrategy(SearchResponse),
    context_schema=Context
)