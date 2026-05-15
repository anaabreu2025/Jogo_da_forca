from src.interface import ESTADOS_FORCA, mostrar_boas_vindas
from src.jogo import carregar_palavra, exibir_palavra_escondida

def jogar():
    mostrar_boas_vindas()
    palavra_secreta = carregar_palavra()
    letras_descobertas = set()
    letras_erradas = set()
    tentativas_maximas = len(ESTADOS_FORCA) - 1

    while len(letras_erradas) < tentativas_maximas:
        print(ESTADOS_FORCA[len(letras_erradas)])
        print(f"Palavra: {exibir_palavra_escondida(palavra_secreta, letras_descobertas)}")
        print(f"Letras erradas: {', '.join(letras_erradas)}")
        print(f"Tentativas restantes: {tentativas_maximas - len(letras_erradas)}")
        
        palpite = input("\nDigite uma letra: ").lower().strip()
        
        if len(palpite) != 1 or not palpite.isalpha():
            print("❌ Input inválido! Por favor, digite apenas uma letra.")
            continue
            
        if palpite in letras_descobertas or palpite in letras_erradas:
            print("⚠️ Já tentaste essa letra. Tenta outra!")
            continue

        if palpite in palavra_secreta:
            letras_descobertas.add(palpite)
            print(f"✅ Boa! A letra '{palpite}' está na palavra.")
            
            if all(letra in letras_descobertas for letra in palavra_secreta):
                print(f"\n🎉 PARABÉNS! Ganhaste! A palavra era: {palavra_secreta.upper()}")
                break
        else:
            letras_erradas.add(palpite)
            print(f"❌ Errado! A letra '{palpite}' não está na palavra.")
            
    else:
        print(ESTADOS_FORCA[-1])
        print(f"\n💀 GAME OVER! Foste enforcado. A palavra era: {palavra_secreta.upper()}")

if __name__ == '__main__':
    jogar()
