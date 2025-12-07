from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()


@tool
def triple(num: float) -> float:
    """
    param num: A number to be tripled.
    returns: The triple of the input number.
    """
    return float(num) * 3


tools = [TavilySearch(), triple]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools(tools)

response = llm.invoke("What is triple the number of the months in a year?")
print(response)
