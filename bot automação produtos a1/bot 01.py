# Bibliotecas = Pacote de Código

import pyautogui
import time    

# pyautogui.click  -> Clicar
# pyautogui.write  -> escreva o Texto
# pyautogui.press  -> apertar uma tecla
# pyautogui.hMOLO000251 LG  Televisao   2   250.0   otkey -> aperta um atlho (hotkey)

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.PAUSE = 0.5

# Passo a Passo do seu programa
# Passo 1: Entrar no Sistema da Empresa
# Abrir o Naavegador
pyautogui.press("win")
pyautogui.write("google chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")  
time.sleep(3)

# Passo 2: Fazer Loguin
# clicar no campo email
pyautogui.click(x=583, y=413)
pyautogui.write("Gtecnico108@gmail.com")

# clicar no campo senha
pyautogui.click(x=447, y=515)
pyautogui.write("123456789Gf#")

# clicar no campo loguin
pyautogui.press("tab")   # Passar para o proximo botão.
pyautogui.press("enter") # entra

# Fazer uma pausa maior para o site carregar
time.sleep(5)

# Passo 3: Abrir a Base de Dados
# Pip install pandas openpyxl
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # passo 4: Cadastrar cada produto
    # codigo
    pyautogui.click(x=601, y=302) # selecionando o campo
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write("MOLO000251")
    pyautogui.press("tab") # passando para o proximo campo
    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab") # passando para o proximo campo
    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab") # passando para o proximo campo
    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") # passando para o proximo campo
    # preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab") # passando para o proximo campo
    # custo 
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab") # passando para o proximo campo
    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") # passando para o proximo campo
    pyautogui.press("enter") # enviadno produto

    # voltar para o inicio da página
    pyautogui.scroll(5000)

# Passo 5: Repetir o passo 4 até acabar  lista de produtos