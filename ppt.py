import random
jogo = ["pedra", "papel", "tesoura"]
score_player = 0
score_machine = 0

escolha = input("Bem-vindo ao Pedra-Papel-Tesoura, desejas jogas contra mim? ").lower()
if escolha == "sim":
    print("Ótimo vamos começar!")
else:
    quit()

while True:
    escolha_tipo = input("Escolha Pedra, Papel, ou Tesoura ou s para sair: ").lower()
    if escolha_tipo == "s":
        break
    if escolha_tipo not in jogo:
        continue
    
    rand = random.choice(jogo)
    if escolha_tipo == "pedra" and rand == "tesoura":
        print(f"Escolha computador: {rand} - Ganhas-te!")
        score_player += 1
    elif escolha_tipo == "papel" and rand == "pedra":
        print(f"Escolha computador: {rand} - Ganhas-te!")
        score_player += 1
    elif escolha_tipo == "tesoura" and rand == "papel":
        print(f"Escolha computador: {rand} - Ganhas-te!")
        score_player += 1
    else:
        print(f"Escolha computador: {rand} - Perdes-te!")
        score_machine += 1

print(f"Score final: User - {score_player} vs Computer - {score_machine}")

"""
# O que fiz inicialmente.. eu sei horrivel..
    if escolha_tipo.lower() == "pedra":
        if rand == "pedra":
            print(f"\nEscolha do computador: {rand} - Empate")
        elif rand == "papel":
            print(f"\nEscolha do computador: {rand} - Perdeste")
            score_machine += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        elif rand == "tesoura":
            print(f"\nEscolha do computador: {rand} - Ganhas-te")
            score_player += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        else:
            print("Escolhe entre os 3 tipos: Pedra, Papel ou Tesoura")
            quit()

    if escolha_tipo.lower() == "papel":
        if rand == "papel":
            print(f"\nEscolha do computador: {rand} - Empate")
        elif rand == "tesoura":
            print(f"\nEscolha do computador: {rand} - Perdeste")
            score_machine += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        elif rand == "pedra":
            print(f"\nEscolha do computador: {rand} - Ganhas-te")
            score_player += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        else:
            print("Escolhe entre os 3 tipos: Pedra, Papel ou Tesoura")
            quit()

    if escolha_tipo.lower() == "tesoura":
        if rand == "tesoura":
            print(f"\nEscolha do computador: {rand} - Empate")
        elif rand == "pedra":
            print(f"\nEscolha do computador: {rand} - Perdeste")
            score_machine += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        elif rand == "papel":
            print(f"\nEscolha do computador: {rand} - Ganhas-te")
            score_player += 1
            print(f"O teu score: {score_player}") 
            print(f"O score da machine: {score_machine}")
        else:
            print("Escolhe entre os 3 tipos: Pedra, Papel ou Tesoura")
            quit()
"""


