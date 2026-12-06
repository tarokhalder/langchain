import requests
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.tools import tool
from bs4 import BeautifulSoup

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

@tool
def search(url: str) -> str:
    """Visit a webpage using its URL and return its text."""

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        ),
        "Accept": (
            "text/html,application/xhtml+xml,"
            "application/xml;q=0.9,*/*;q=0.8"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Cache-Control": "max-age=0"
    }

    response = requests.get(
        url=url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup([
        "script", "style", "nav", "footer", "header"
    ]):
     tag.decompose()
    problem = soup.select_one(".problem-statement")
    if problem:
        return problem.get_text(separator="\n", strip=True)
    return soup.get_text(separator="\n", strip=True)



llm_with_tools = llm.bind_tools([search])

response = llm_with_tools.invoke(
    "Extact same information from the link"
    "https://httpbin.org/html"
)

for tool_call in response.tool_calls:

    if tool_call["name"] == "search":

        result = search.invoke(tool_call["args"])

        final_response = llm.invoke([
            ("human", f"""
            Here is the problem statement:

            {result}

            Extract Same information in English
            """)
        ])
        print(final_response.content)
