from tavily import TavilyClient  # type: ignore[import]
from dotenv import load_dotenv
import os

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_web(query):
    results = tavily_client.search(query=query, limit=5)
    return results