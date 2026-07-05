# pip install -U langchain-community ddgs wikipedia
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

# Underlying tools (kept private — note the leading underscore)
_search = TavilySearch(max_results=5)
_wiki = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())


@tool
def search_tool(query: str) -> str:
    """Search the web for current and recent information on a topic."""
    return _search.run(query)


@tool
def wiki_tool(query: str) -> str:
    """Look up background information and definitions on Wikipedia."""
    return _wiki.run(query)