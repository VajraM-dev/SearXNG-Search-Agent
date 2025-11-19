from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="gpt-5-nano",
    stream_usage=os.environ.get("STREAM_USAGE", "True") == "True",
    temperature=float(os.environ.get("TEMPERATURE", 0.0)),
    # max_tokens=os.environ.get("MAX_TOKENS"),
    reasoning_effort=os.environ.get("REASONING_EFFORT", "low"),
    max_retries=int(os.environ.get("MAX_RETRIES", 2)),
)

# messages = [
#     (
#         "system",
#         "You are a helpful assistant that translates English to French. Translate the user sentence.",
#     ),
#     ("human", "I love programming."),
# ]

# for chunk in llm.stream(messages):
#     print(chunk.content, end="", flush=True)