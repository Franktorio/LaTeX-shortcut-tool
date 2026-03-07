from PIL import Image
import pyperclip
from io import BytesIO
import win32clipboard

def send_to_clipboard(image_content):
    """Injects raw binary image data into the Windows clipboard."""

    img = Image.open(BytesIO(image_content)).convert("RGBA")
    background = Image.new("RGB", img.size, (255, 255, 255))
    background.paste(img, mask=img.split()[3])
    output = BytesIO()
    background.save(output, "BMP")
    data = output.getvalue()[14:]
    output.close()

    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    win32clipboard.CloseClipboard()
    
def get_clipboard():
    """Returns the current content of the clipboard as a string."""
    return pyperclip.paste()

def set_clipboard(text: str):
    """Sets the clipboard content to the given text."""
    pyperclip.copy(text)