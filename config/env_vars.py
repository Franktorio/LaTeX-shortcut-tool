# config\env_vars.py
# Load environment variables from .env file

PRINT_PREFIX = "ENV VARS"

import os
from dotenv import load_dotenv
from typing import Optional, Sequence

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

def _get_env_int(key: str, default: Optional[int | str] = None) -> int:
    """Helper function to get integer from environment with error handling"""
    value = os.getenv(key, default)
    if value is None:
        raise ValueError(f"Required environment variable {key} not found")
    try:
        print(f"[INFO] [{PRINT_PREFIX}] Loaded integer env var {key}={value}")
        return int(value)
    except ValueError:
        raise ValueError(f"Environment variable {key} must be a valid integer, got: {value}")

def _get_env_int_list(key: str, default: Optional[Sequence[int] | str] = None) -> list[int]:
    """Helper function to get comma-separated integers from environment"""
    value = os.getenv(key)
    if value is None:
        if default is None:
            raise ValueError(f"Required environment variable {key} not found")
        if isinstance(default, (list, tuple)):
            print(f"[INFO] [{PRINT_PREFIX}] Using default integer list for env var {key}={default}")
            return [int(x) for x in default]
        value = str(default)
    try:
        print(f"[INFO] [{PRINT_PREFIX}] Loaded integer list env var {key}={value}")
        return [int(x.strip()) for x in value.split(',') if x.strip()]
    except ValueError:
        raise ValueError(f"Environment variable {key} must be comma-separated integers, got: {value}")

def _get_env_str_list(key: str, default: Optional[Sequence[str] | str] = None) -> list[str]:
    """Helper function to get comma-separated strings from environment"""
    value = os.getenv(key)
    if value is None:
        if default is None:
            raise ValueError(f"Required environment variable {key} not found")
        if isinstance(default, (list, tuple)):
            print(f"[INFO] [{PRINT_PREFIX}] Using default string list for env var {key}={default}")
            return [str(x) for x in default]
        value = str(default)
    print(f"[INFO] [{PRINT_PREFIX}] Loaded string list env var {key}={value}")
    return [x.strip() for x in value.split(',') if x.strip()]
    
def _get_env_bool(key: str, default: Optional[bool | str] = None) -> bool:
    """Helper function to get boolean from environment"""
    value = os.getenv(key)
    if value is None:
        if default is None:
            raise ValueError(f"Required environment variable {key} not found")
        value = str(default)
        print(f"[INFO] [{PRINT_PREFIX}] Using default boolean env var {key}={value}")
    else:
        print(f"[INFO] [{PRINT_PREFIX}] Loaded boolean env var {key}={value}")
    return value.lower() in ('true', '1', 'yes')
    
LLM_API_BASE_URL = os.getenv('LLM_API_BASE_URL', 'https://api.groq.com/openai/v1/chat/completions')
LLM_API_KEY = os.getenv('LLM_API_KEY', '')

INITIAL_PROMPT = os.getenv('INITIAL_PROMPT', 
                           'You are a tool that returns LaTeX code snippets based on user descriptions. '
                           'Only return the LaTeX code without any explanations. Use fractions and square roots where appropriate. '
                           'For example, if the user says "the square root of x plus 1", you should return "\\sqrt{x + 1}". '
                           'If the user says "the fraction of a over b", you should return "\\frac{a}{b}". '
                           'Always return valid LaTeX code that can be rendered by standard LaTeX compilers.'
                           'The returned code will be sent to a LaTeX rendering API, so it should be properly formatted and escaped as needed.'
                           )

LATEX_API = os.getenv('LATEX_API', 'https://latex.codecogs.com/png.image?\dpi{300}')