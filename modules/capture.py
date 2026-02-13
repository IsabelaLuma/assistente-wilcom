import time
from pynput import mouse, keyboard
import json
import os

class ActionRecorder:
    def __init__(self, log_file="user_actions.json"):
        self.log_file = log_file
        self.actions = []
        self.is_recording = False
        self.start_time = None

    def _get_elapsed(self):
        return time.time() - self.start_time

    def on_click(self, x, y, button, pressed):
        if pressed and self.is_recording:
            self.actions.append({
                "type": "click",
                "x": x,
                "y": y,
                "button": str(button),
                "time": self._get_elapsed()
            })

    def on_press(self, key):
        if self.is_recording:
            try:
                k = key.char
            except AttributeError:
                k = str(key)
            
            self.actions.append({
                "type": "keypress",
                "key": k,
                "time": self._get_elapsed()
            })

    def start(self):
        self.actions = []
        self.start_time = time.time()
        self.is_recording = True
        
        self.mouse_listener = mouse.Listener(on_click=self.on_click)
        self.key_listener = keyboard.Listener(on_press=self.on_press)
        
        self.mouse_listener.start()
        self.key_listener.start()
        print("Gravação iniciada... Pressione Ctrl+C no terminal para parar.")

    def stop(self):
        self.is_recording = False
        self.mouse_listener.stop()
        self.key_listener.stop()
        
        with open(self.log_file, "w") as f:
            json.dump(self.actions, f, indent=4)
        print(f"Gravação salva em {self.log_file}")

if __name__ == "__main__":
    recorder = ActionRecorder()
    try:
        recorder.start()
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        recorder.stop()
