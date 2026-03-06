import time
import src.keyboard_listener as keyboard_listener

keyboard_listener.register_listener()

if __name__ == "__main__":
    print("LaTeX Shortcut Tool is running.")
    print("Copy any text and press Alt+L to convert it to LaTeX.")
    print("Press Ctrl+C to exit.")
    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("Exiting...")
