import keyboard
import src.keyboard_listener as keyboard_listener

keyboard_listener.register_listener()

if __name__ == "__main__":
    print("LaTeX Shortcut Tool is running.")
    print("Select any text and press Alt+L to convert it to LaTeX.")
    print("Press Esc to exit.")
    keyboard.wait("esc")
    print("Exiting...")
