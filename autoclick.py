import pyautogui, time
from time import sleep
from pynput.keyboard import Key, Listener
from threading import Thread

def stop_autoclicker():
    print("Stopping Autoclicker...")
    exit()

def autoclicker():
    for i in range (100):
        pyautogui.click()
        print("clicked")
        sleep(0.1)
    stop_autoclicker()

def on_press(key):
    if hasattr(key, 'char') and key.char == 'x':
        print("Starting Autoclicker...")
        autoclicker_thread = Thread(target=autoclicker)
        autoclicker_thread.start()
        print("Autoclicker Thread Started")

def on_release(key):
    if hasattr(key, 'char') and key.char == 'v':
        stop_autoclicker()

with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()