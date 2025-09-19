import pyautogui
import time

# Tempo de delay
pyautogui.PAUSE = 0.7

#-----------------------------------------------------------------

# Passo 1: Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login

# Abrir o navegador de preferencia 
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Digita o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Espera 3 segundos 
time.sleep(3)

#-----------------------------------------------------------------

# Passo 2: Fazer o login

# Preencher o e-mail
pyautogui.click(x=409, y=432)
pyautogui.write("aaaa@gmail.com")
# Preencher a senha
pyautogui.click(x=397, y=525)
pyautogui.write("Agj15Faj.")
# Pressionar o botão de logar 
pyautogui.press("tab")
pyautogui.press("enter")

# Espera 3 segundos 
time.sleep(3)

#-----------------------------------------------------------------

# Passo 3: Importar base de dados 

import pandas

Tabela = pandas.read_csv("produtos.csv")

#-----------------------------------------------------------------

# Passo 4: Cadastrar 1 produto

pyautogui.click(x=397, y=314)

codigo = "MOLO000251"
pyautogui.write(codigo)

marca = "Logitech"
pyautogui.press("tab")
pyautogui.write(marca)

tipo = "Mouse"
pyautogui.press("tab")
pyautogui.write(tipo)

categoria = "1"
pyautogui.press("tab")
pyautogui.write(categoria)

preco_unitario = "25.95"
pyautogui.press("tab")
pyautogui.write(preco_unitario)

custo = "6.50"
pyautogui.press("tab")
pyautogui.write(custo)

obs = ""
pyautogui.press("tab")
pyautogui.write(obs)

pyautogui.press("tab")
pyautogui.press("enter")

pyautogui.scroll(1000)

#-----------------------------------------------------------------

# Passo 5: Repetir para todos os produtos

for linha in Tabela.index :

    pyautogui.click(x=397, y=314)

    codigo = Tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    marca = Tabela.loc[linha, "marca"]
    pyautogui.press("tab")
    pyautogui.write(marca)

    tipo = Tabela.loc[linha, "tipo"]
    pyautogui.press("tab")
    pyautogui.write(tipo)

    categoria = str(Tabela.loc[linha, "categoria"])
    pyautogui.press("tab")
    pyautogui.write(categoria)

    preco_unitario = str(Tabela.loc[linha, "preco_unitario"])
    pyautogui.press("tab")
    pyautogui.write(preco_unitario)

    custo = str(Tabela.loc[linha, "custo"])
    pyautogui.press("tab")
    pyautogui.write(custo)

    obs = str(Tabela.loc[linha, "obs"])
    pyautogui.press("tab")

    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(1000)