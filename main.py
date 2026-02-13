import sys
import os
from modules.capture import ActionRecorder
from modules.generator import ArtGenerator

def menu():
    print("\n--- Assistente Inteligente Wilcom ---")
    print("1. Iniciar Aprendizado (Gravar Ações)")
    print("2. Gerar Arte (Reproduzir Padrão Aprendido)")
    print("3. Sair")
    return input("Escolha uma opção: ")

def main():
    # Garante que os arquivos de log fiquem no diretório do projeto
    log_file = os.path.join(os.path.dirname(__file__), "user_actions.json")
    recorder = ActionRecorder(log_file=log_file)
    generator = ArtGenerator(log_file=log_file)

    while True:
        choice = menu()
        
        if choice == '1':
            print("\nO app vai gravar seus cliques e teclas no Wilcom.")
            print("Foque na janela do Wilcom e comece a trabalhar.")
            print("Pressione Ctrl+C no terminal para parar a gravação.")
            try:
                recorder.start()
                # Mantém o script rodando enquanto a gravação acontece em background
                while True:
                    import time
                    time.sleep(1)
            except KeyboardInterrupt:
                recorder.stop()
        
        elif choice == '2':
            print("\nO app vai tentar reproduzir o que aprendeu.")
            print("Certifique-se que o Wilcom está aberto e na tela inicial.")
            generator.play_actions()
        
        elif choice == '3':
            print("Saindo...")
            sys.exit()
        
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
