import pyautogui
import keyboard
import threading
import time
import sys

INTERVAL = 150  # seconds
running = False


def press_ctrl_loop():
    global running
    while running:
        pyautogui.keyDown("ctrl")
        time.sleep(0.05)
        pyautogui.keyUp("ctrl")
        time.sleep(INTERVAL)


def start():
    global running
    if not running:
        running = True
        threading.Thread(target=press_ctrl_loop, daemon=True).start()


def stop():
    global running
    running = False
    sys.exit(0)


keyboard.add_hotkey("ctrl+alt+9", start)
keyboard.add_hotkey("ctrl+alt+0", stop)

keyboard.wait()
