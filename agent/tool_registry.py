import json
from tools.fetch import fetch_page
from tools.search import web_search
from tools.notes import save_notes, get_notes

def search_tools(query: str): # Search the internet
    """
    Search the internet for relevant research information.
    Args:
    query: The topic or question to search for.
    """
    print(f"\n[TOOL] Searching: {query}")
    results = web_search(query,max_result=5)
    return json.dumps(results, ensure_ascii=False)

def fetch_tool(url: str): # For Reading a Website
    """
    Fetch a website and extract a readable content.
    Args:
    url: The URL of article to read.
    """
    print(f"[TOOL] Reading: {url}")
    page = fetch_page(url)
    return json.dumps(page, ensure_ascii=False)

def save_resarch_notes(text:str,source:str,title: str="",topic: str="")->str:
    """
    Save a research finding with its source URL.
    Args:
    text: A research finding or supporting expert
    source: The original source URL
    title: The article title
    topic: The research topic
    """
    print(f"[TOOL] Saving research notes: {title}")
    note = save_notes(text=text, source=source, title=title, topic=topic)
    return json.dumps(note, ensure_ascii=False)

GEMINI_TOOLS = [search_tools, fetch_page, save_resarch_notes] # Tools for gemini

OLLAMA_TOOLS = [  # Tools for ollama
    {
        "type": "function",
        "function":{
            "name":"search_tools",
            "description":"Search the internet for research the information",
            "parameters":{
                "type":"object",
                "properties":{
                    "query":{
                        "type":"string",
                        "description":"research sarch query"
                    }
                },
                "required":["query"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"fetch_page",
            "description":"Read a web page and extract its content",
            "parameter":{
                "type":"object",
                "properties":{
                    "url":{
                        "type":"string",
                        "description":"Article URL"
                    }
                },
                "required":["url"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"save_resarch_notes",
            "description":"Save a research to finding with its sources",
            "parameter":{
                "type":"object",
                "properties":{
                    "text":{"type":"string"},
                    "source":{"source":"string"},
                    "title":{"title":"string"},
                    "topic":{"topic":"string"}
                },
                "required":["text","source"]
            }
        }
    }
]

AVAILABLE_FUNCTIONS = {
    "search_tools": search_tools,
    "fetch_page": fetch_page,
    "save_resarch_notes": save_resarch_notes
}