import keyboard
import time
import pyautogui
from src.groq import query_groq_with_initial_prompt
from src.latex import get_latex_render
from src.clipboard import send_to_clipboard, get_clipboard, set_clipboard

def on_alt_l():
    """Handler for the Alt+L hotkey. Prompts the user for a query, sends it to the Groq API, and prints the response."""
    # Copy clipboard content to the query variable
    
    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.1)
    
    query = get_clipboard()
    
    if not query:
        print("No text found in clipboard. Please copy some text and try again.")
        return


    response = query_groq_with_initial_prompt(query)

    if not response:
        print("No response received from the API.")
        return

    print(f"Groq response: {response}")

    # Render the LaTeX to an image and paste it
    image_bytes = get_latex_render(response)
    if not image_bytes:
        print("Failed to render LaTeX image; pasting raw LaTeX text instead.")
        set_clipboard(response)
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')
        return

    send_to_clipboard(image_bytes)
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'v')

def register_listener():
    """Registers the Alt+L hotkey to trigger the on_alt_l function."""
    keyboard.add_hotkey('alt+l', on_alt_l)
    print("Hotkey registered: Alt+L")