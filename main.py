import random

def jogo_adivinhacao():
    print("🎲 Bem-vindo ao Jogo de Adivinhação! 🎲")
    print("Eu pensei em um número entre 1 e 20... tente adivinhar!")

    numero_secreto = random.randint(1, 20)
    tentativas = 0

    while True:
        chute = input("Digite seu palpite (ou 'sair' para encerrar): ")

        # Validação de entrada
        if chute.strip() == "":
            print("⚠️ Entrada inválida! Digite um número ou 'sair'.")
            continue  

        if chute.lower() == "sair":
            print("👋 Você desistiu do jogo.")
            break  

        if not chute.isdigit():
            print("⚠️ Digite apenas números inteiros!")
            continue  

        chute = int(chute)

        if chute < 1 or chute > 20:
            print("⚠️ O número deve estar entre 1 e 20.")
            continue  

        tentativas += 1

        if chute == numero_secreto:
            print(f"🎉 Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
            break  
        elif chute < numero_secreto:
            print("🔼 O número é maior!")
        else:
            print("🔽 O número é menor!")

    print("Fim do jogo. Obrigado por jogar!")

if _name_ == "_main_":
    jogo_adivinhacao()
