import requests
from urllib.parse import quote
from config.env_vars import LATEX_API


def get_latex_render(latex_code: str) -> bytes:
    """Fetches a PNG rendering of the given LaTeX code from the CodeCogs API."""
    try:
        url = LATEX_API + quote(latex_code)
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.content
    except Exception as e:
        print(f"Error fetching LaTeX render: {e}")
        return b"" # empty bytes 

