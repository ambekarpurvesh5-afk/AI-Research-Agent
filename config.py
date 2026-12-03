import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
GEMINI_MODEL= os.getenv("GEMINI_MODEL","gemini-2.5-flash")
OLLAMA_MODEL= os.getenv("OLLAMA_MODEL","llama3.1:8b")
OLLAMA_URL= os.getenv("OLLAMA_URL","http://localhost:11434")
TANVILY_API_KEY= os.getenv("TANVILY_API_KEY")
