import pyautogui, pandas as pd
import time

# pyautogui.click()
# pyautogui.hotkey()
# pyautogui.press()

pyautogui.PAUSE = 0.3

# Acessar o navegador

pyautogui.press("win")
pyautogui.write("firefox")
pyautogui.press("enter")

# Acessar a página

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Esperar carregar
time.sleep(2)

# Fazer login

pyautogui.click(x=1029, y=398)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.press("tab")
pyautogui.press("enter")

tabela = pd.read_csv("produtos.csv")

# Fazer o registro do dados
for linha in tabela.index:
    pyautogui.click(x=1056, y=281)
    pyautogui.press("press")
    codigo = tabela.loc[linha]["codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")
    marca = tabela.loc[linha]["marca"]
    pyautogui.write(str(marca))
    pyautogui.press("tab")
    tipo = tabela.loc[linha]["tipo"]
    pyautogui.write(str(tipo))
    pyautogui.press("tab")
    categoria = tabela.loc[linha]["categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")
    preco = tabela.loc[linha]["preco_unitario"]
    pyautogui.write(str(preco))
    pyautogui.press("tab")
    custo = tabela.loc[linha]["custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")
    obs = str(tabela.loc[linha]["obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")  # Passar para o botão de enviar
    pyautogui.press("enter")  # Clicar em enviar

    # Voltar para o inicio da tela
    pyautogui.scroll(5000)
