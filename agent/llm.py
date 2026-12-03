import requests
from google import genai
from google.genai import types

from config import(
    GEMINI_API_KEY, GEMINI_MODEL, OLLAMA_MODEL, OLLAMA_URL
)

DEFAULT_SYSTEM_PROMPT = """
You are a careful AI research assistant.

Your responsiblities:
1. Provide accurate and clear answers.
2. Avoid making unsupported claims.
3. Explain complex concepts simply.
4. Admit when information is uncertain.
5. Never invent sources or reference.
"""

def ask_cloud(prompt, system_prompt):
    """Send request to Gemini Cloud."""
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=system_prompt)
    )
    if not response.text:
        raise RuntimeError("Gemini returned an empty response")
    return response.text

def ask_local(prompt, system_prompt):
    """Send request to local Ollama model."""
    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={"model":OLLAMA_MODEL, "messages":[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":prompt}
        ], "stream": False},
        timeout=180
    )
    response.raise_for_status()
    result = response.json()
    answer = result.get("message",{}).get("content")
    if not answer:
        raise RuntimeError("Ollama returned an empty response")
    return answer

def ask_llm(prompt, system_prompt=DEFAULT_SYSTEM_PROMPT):
        cloud_error_message = None
        try:
            print("\n[SERVER] Connecting to Gemini Cloud...")
            answer = ask_cloud(prompt, system_prompt)
            print("[SERVER] Gemini Cloud selected.")
            return answer
        except Exception as error:
            cloud_error_message = str(error)
            print("\n[WARNING] Gemini Cloud is unavalaible.")
            print("[SERVER] Switching to local Ollama...")
    
        try:
            answer = ask_local(prompt, system_prompt)
            print("[SERVER] Ollama local selected.")
            return answer
        except Exception as local_error:
            raise RuntimeError(f"Both servers failed.\n"
                               f"Gemini: {cloud_error_message}\n"
                               f"Ollama: {local_error}")from local_error