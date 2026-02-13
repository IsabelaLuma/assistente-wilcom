# Guia de Uso: Assistente Inteligente para Wilcom Embroidery Studio

Este documento detalha como configurar e utilizar o Assistente Inteligente para Wilcom Embroidery Studio, um aplicativo Python projetado para aprender padrões de uso e automatizar tarefas dentro do software Wilcom.

## 1. Pré-requisitos

Para utilizar este assistente, você precisará dos seguintes softwares instalados em seu sistema Windows:

*   **Python 3.x**: A linguagem de programação principal. Recomenda-se a versão mais recente (3.9+).
*   **Visual Studio Code (VS Code)**: Um editor de código-fonte leve e poderoso, ideal para desenvolvimento Python.
*   **Wilcom Embroidery Studio**: O software de bordado que será automatizado.

## 2. Configuração do Ambiente de Desenvolvimento

### 2.1. Instalação do Python

1.  Baixe o instalador do Python para Windows no site oficial: [python.org](https://www.python.org/downloads/windows/)
2.  Execute o instalador. **Muito importante**: Certifique-se de marcar a opção "Add Python X.X to PATH" durante a instalação para que o Python seja acessível via linha de comando.
3.  Abra o Prompt de Comando (CMD) ou PowerShell e verifique a instalação digitando:
    ```bash
    python --version
    pip --version
    ```
    Você deverá ver as versões instaladas do Python e do pip (gerenciador de pacotes).

### 2.2. Instalação do Visual Studio Code

1.  Baixe o VS Code no site oficial: [code.visualstudio.com](https://code.visualstudio.com/)
2.  Execute o instalador e siga as instruções. Recomenda-se manter as opções padrão.

### 2.3. Instalação de Extensões do VS Code (Opcional, mas Recomendado)

1.  Abra o VS Code.
2.  Vá para a aba de Extensões (Ctrl+Shift+X).
3.  Pesquise e instale a extensão "Python" da Microsoft. Isso fornecerá recursos como realce de sintaxe, depuração e autocompletar.

## 3. Configuração do Projeto

### 3.1. Criar a Pasta do Projeto

1.  Crie uma pasta em um local de sua preferência, por exemplo, `C:\Users\SeuUsuario\Documents\wilcom_assistant`.
2.  Abra esta pasta no VS Code (File > Open Folder...).

### 3.2. Copiar os Arquivos do Projeto

Copie os arquivos `main.py`, `requirements.txt` e a pasta `modules` (com `capture.py`, `processor.py`, `generator.py`) para dentro da pasta `wilcom_assistant` que você criou.

### 3.3. Instalação das Dependências

1.  No VS Code, abra o Terminal Integrado (Terminal > New Terminal ou Ctrl+Shift+`).
2.  Certifique-se de que o terminal está na pasta raiz do seu projeto (`wilcom_assistant`).
3.  Instale as bibliotecas Python necessárias executando o seguinte comando:
    ```bash
    pip install -r requirements.txt
    ```
    Este comando instalará `pynput`, `pyautogui`, `pywinauto`, `pyembroidery` e `pillow`.

## 4. Uso do Aplicativo

O assistente opera em dois modos principais: **Aprendizado** (gravação de ações) e **Geração** (reprodução de ações).

### 4.1. Modo de Aprendizado (Gravar Ações)

Este modo permite que o aplicativo registre seus movimentos de mouse e teclas enquanto você interage com o Wilcom.

1.  Abra o Wilcom Embroidery Studio.
2.  No Terminal do VS Code (na pasta `wilcom_assistant`), execute o script principal:
    ```bash
    python main.py
    ```
3.  No menu, escolha a opção `1` para "Iniciar Aprendizado".
4.  O terminal informará que a gravação foi iniciada. **Rapidamente, foque na janela do Wilcom.**
5.  Realize as ações que você deseja que o assistente aprenda (ex: criar um texto, aplicar um ponto específico, etc.).
6.  Quando terminar de gravar, volte para o Terminal do VS Code e pressione `Ctrl+C` para parar a gravação. As ações serão salvas em `user_actions.json`.

### 4.2. Modo de Geração (Reproduzir Padrão Aprendido)

Este modo reproduz as ações gravadas, automatizando o Wilcom.

1.  Abra o Wilcom Embroidery Studio e deixe-o em um estado inicial adequado (ex: tela em branco).
2.  No Terminal do VS Code, execute o script principal:
    ```bash
    python main.py
    ```
3.  No menu, escolha a opção `2` para "Gerar Arte".
4.  O aplicativo aguardará 5 segundos antes de iniciar a reprodução. **Certifique-se de que a janela do Wilcom esteja ativa e visível durante este tempo.**
5.  Observe o assistente reproduzir as ações gravadas.

## 5. Estrutura do Código

O projeto é organizado em `main.py` e uma pasta `modules` com três arquivos:

*   `main.py`: O ponto de entrada do aplicativo, gerencia o menu e coordena os módulos.
*   `modules/capture.py`: Contém a classe `ActionRecorder`, responsável por capturar eventos de mouse e teclado.
*   `modules/generator.py`: Contém a classe `ArtGenerator`, que reproduz as ações gravadas e interage com o Wilcom.
*   `modules/processor.py`: (Ainda em desenvolvimento para análise avançada) Contém a classe `EmbroideryAnalyzer` para ler e extrair informações de arquivos de bordado usando `pyembroidery`.

## 6. Considerações Importantes e Limitações

*   **Automação de GUI**: A automação de interface gráfica (GUI) pode ser frágil. Mudanças na interface do Wilcom (atualizações, redimensionamento de janelas) podem quebrar os scripts de reprodução.
*   **Precisão**: A reprodução é baseada em coordenadas de tela e sequências de teclas. Pequenas variações podem causar resultados inesperados.
*   **Aprendizado Avançado**: O módulo `processor.py` é um ponto de partida para um "aprendizado" mais inteligente, como identificar padrões em arquivos de bordado. Isso exigiria algoritmos mais complexos de visão computacional e análise de dados para ser totalmente funcional.
*   **Wilcom API**: O Wilcom possui uma API Web ([wilcom.com/web-api](https://wilcom.com/web-api)) que seria a forma mais robusta de integração, mas requer uma licença e conhecimento de desenvolvimento web. A abordagem atual foca na automação de GUI para ser mais acessível.

## Referências

[1] Python.org. *Python Releases for Windows*. Disponível em: [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/)
[2] Visual Studio Code. *Download Visual Studio Code*. Disponível em: [https://code.visualstudio.com/](https://code.visualstudio.com/)
[3] GitHub. *EmbroidePy/pyembroidery*. Disponível em: [https://github.com/EmbroidePy/pyembroidery](https://github.com/EmbroidePy/pyembroidery)
[4] Wilcom. *Embroidery Web API*. Disponível em: [https://wilcom.com/web-api](https://wilcom.com/web-api)
