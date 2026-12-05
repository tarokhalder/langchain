from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

@tool
def get_tarok_info():
    """Get information about Tarok."""
    return "Tarok is a good boy."

llm_with_tools = llm.bind_tools([get_tarok_info] , parallel_tool_calls=True)

response = llm_with_tools.invoke(
    "Tell me about Tarok"
)

print(response.tool_calls)
