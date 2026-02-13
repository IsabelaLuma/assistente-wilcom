@echo off
SETLOCAL EnableDelayedExpansion

echo ======================================================
echo    ASSISTENTE INTELIGENTE WILCOM - INSTALADOR
echo ======================================================
echo.

:: Verifica se o Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python nao encontrado.
    echo [!] Por favor, instale o Python em: https://www.python.org/downloads/
    echo [!] Marque a opcao "Add Python to PATH" durante a instalacao.
    pause
    exit
)

echo [+] Python detectado.
echo [+] Instalando bibliotecas necessarias (isso pode levar um minuto)...
echo.

:: Instala as dependências
python -m pip install --upgrade pip
python -m pip install pynput pyautogui pywinauto pyembroidery pillow

if %errorlevel% neq 0 (
    echo.
    echo [!] Erro ao instalar bibliotecas. Verifique sua conexao com a internet.
    pause
    exit
)

echo.
echo [+] Tudo pronto! Abrindo o Assistente Wilcom...
echo.
timeout /t 3 >nul

:: Roda o programa
python main.py

pause
