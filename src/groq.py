import requests
from config.env_vars import LLM_API_KEY, INITIAL_PROMPT, LLM_API_BASE_URL

def query_groq_with_initial_prompt(query: str) -> str:
    """Sends a query to Groq API with the initial prompt."""
    
    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "llama-3.3-70b-versatile", # TODO: make this configurable via env vars
        "messages": [
            {"role": "system", "content": INITIAL_PROMPT},
            {"role": "user", "content": query}
        ],
        "temperature": 0.1,
        "max_tokens": 300
    }

    try:
        response = requests.post(LLM_API_BASE_URL, json=payload, headers=headers)
        response.raise_for_status()
        
        result = response.json()
        return result['choices'][0]['message']['content'].strip()
    
    except Exception as e:
        print(f"API Error: {e}")
        return ""