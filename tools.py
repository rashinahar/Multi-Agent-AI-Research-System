from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from rich import print
from dotenv import load_dotenv
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) -> str:
    """Search the web for recent and reliable informaton on a topic. Returns Titles, URLs and snippets."""
    results = tavily.search(query= query, max_results=5)
    
    out =[]
   
    for r in results['results']:
        out.append(
            f"Title : {r['title']}\n"
            f"URL : {r['url']}\n"
            f"Snippet: {r['content'][:300]}\n"
        )
        
    return "\n----------\n".join(out)

@tool
def web_scrape(url : str) -> str:
    """Scrape the content of a webpage. Returns the text content of the page."""
    try:
        resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, 'html.parser')
        for tag in soup(['script', 'style','nav','footer']):
            tag.decompose()
        return soup.get_text(separator='\n', strip=True)[:3000]  # Limit to first 1000 characters
    except Exception as e:
        return f"Error fetching the URL: {str(e)}"
    
   