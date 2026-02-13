@echo off
echo ======================================================
echo    GERADOR DE EXECUTAVEL (.EXE) - ASSISTENTE WILCOM
echo ======================================================
echo.

:: Verifica se o Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Erro: Python nao encontrado. Instale em python.org
    pause
    exit
)

echo [+] Instalando ferramentas de build...
python -m pip install --upgrade pip
python -m pip install pyinstaller pynput pyautogui pywinauto pyembroidery pillow

echo.
echo [+] Gerando o arquivo .EXE (isso pode levar alguns minutos)...
echo.

:: Comando do PyInstaller para gerar um executavel unico
:: --onefile: Gera apenas um arquivo .exe
:: --noconsole: Nao abre a janela preta do terminal (opcional, removido para facilitar debug)
:: --name: Nome do executavel
pyinstaller --onefile --name "Assistente_Wilcom_IA" main.py

if %errorlevel% neq 0 (
    echo.
    echo [!] Erve ao gerar o executavel.
    pause
    exit
)

echo.
echo ======================================================
echo [+] SUCESSO! O executavel esta na pasta "dist"
echo ======================================================
echo.
pause
