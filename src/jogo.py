import random
import os

def carregar_palavra():
    caminho = os.path.join("data", "palavras.txt")
    with open(caminho, "r", encoding="utf-8") as f:
        palavras = f.read().splitlines()
    return random.choice(palavras).lower()

def exibir_palavra_escondida(palavra, letras_descobertas):
    return " ".join([letra if letra in letras_descobertas else "_" for letra in palavra])
