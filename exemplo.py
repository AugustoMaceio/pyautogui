import pyautogui
import time

pyautogui.FAILSAFE = True

# Aguarda o usuário preparar o ambiente
time.sleep(3)

# PASSO 1 - Ativar janela do navegador
pyautogui.click(200, 200)   # clique em uma área do navegador

# PASSO 2 - Digitar a URL
pyautogui.hotkey("ctrl", "l")   # seleciona barra de endereço
time.sleep(0.5)
pyautogui.write("https://www.wikipedia.org")
pyautogui.press("enter")

# Aguarda carregar
time.sleep(3)

# Digitar termo pesquisado
pyautogui.write("Inteligência Artificial")
pyautogui.press("enter")

# PASSO 4 - Screenshot
screenshot = pyautogui.screenshot()
screenshot.save("resultado_wikipedia.png")
print("Screenshot salva como 'resultado_wikipedia.png'")
# Aguarda o usuário preparar o ambiente
time.sleep(3)

# PASSO 5 - Clicar no campo de pesquisa da Wikipedia
pyautogui.click(864, 462)  # ajuste conforme sua tela
time.sleep(0.5)

# PASSO 6 - Selecionar todo o texto
pyautogui.hotkey("ctrl", "a")

# Copia com CTRL+C
pyautogui.hotkey("ctrl", "c")
time.sleep(0.5)

# PASSO 7 - Abrir o Bloco de Notas (Windows)
pyautogui.hotkey("win")
time.sleep(1)
pyautogui.write("notepad")
time.sleep(1)
pyautogui.press("enter")

# Aguarda abrir
time.sleep(2)

# PASSO 8 - Colar o conteúdo
pyautogui.hotkey("ctrl", "v")

# PASSO 9 - Salvar o arquivo (no Windows)
pyautogui.hotkey("ctrl", "s")
time.sleep(1)
pyautogui.write("texto_copiado.txt")
pyautogui.press("enter")

print("Texto copiado da Wikipedia e colado no Bloco de Notas com sucesso!")

