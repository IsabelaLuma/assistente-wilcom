import json
import time
import pyautogui
from pywinauto import Application

class ArtGenerator:
    def __init__(self, log_file="user_actions.json"):
        self.log_file = log_file

    def play_actions(self):
        try:
            with open(self.log_file, "r") as f:
                actions = json.load(f)
        except FileNotFoundError:
            print("Nenhum padrão aprendido encontrado.")
            return

        print("Iniciando reprodução em 5 segundos... Abra o Wilcom!")
        time.sleep(5)

        # Conectar ao Wilcom (ajuste o título da janela se necessário)
        try:
            app = Application(backend="uia").connect(title_re=".*Wilcom.*", timeout=10)
            wilcom_window = app.top_window()
            wilcom_window.set_focus()
        except pywinauto.findwindows.ElementNotFoundError:
            print("Janela do Wilcom não encontrada. A automação pode falhar.")

        last_time = 0
        for action in actions:
            wait_time = action["time"] - last_time
            time.sleep(max(0, wait_time))
            
            if action["type"] == "click":
                pyautogui.click(action["x"], action["y"])
                print(f"Clicando em: {action['x']}, {action['y']}')
            
            elif action["type"] == "keypress":
                # Usar pyautogui para teclas simples e pywinauto para comandos complexos
                try:
                    pyautogui.press(action["key"])
                except Exception:
                    wilcom_window.type_keys(action["key"], with_spaces=True)
                print(f"Pressionando tecla: {action['key']}')
            
            last_time = action["time"]

if __name__ == "__main__":
    gen = ArtGenerator()
    # Exemplo de uso: gen.play_actions()
