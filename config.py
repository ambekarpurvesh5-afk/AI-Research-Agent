import os
from dotenv import load_dotenv
load_dotenv()
PRIMARY_LLM= os.getenv("PRIMARY_LLM", "gemini").lower()
GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
GEMINI_MODEL= os.getenv("GEMINI_MODEL","gemini-3.8-flash")
OLLAMA_MODEL= os.getenv("OLLAMA_MODEL","llama3.1:8b")
OLLAMA_URL= os.getenv("OLLAMA_URL","http://localhost:11434")
TAVILY_API_KEY= os.getenv("TAVILY_API_KEY")
FALLBACK_MODELS = [
    model.strip()
    for model in os.getenv("FALLBACK_MODELS","llama3.1:8b,deepseek--r1:8b").split(",")
    if model.strip()
]
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")