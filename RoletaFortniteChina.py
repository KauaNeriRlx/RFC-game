armas = []
tipos = ["Revólver", "AK-47", "Sniper", "Pistola"]

for i in range(2):
    print(f"\n--- Arma {i+1} ---")
    print("[1] Revólver")
    print("[2] AK-47")
    print("[3] Sniper")
    print("[4] Pistola")

    escolha = int(input("Escolha sua opção: "))
    tipo = tipos[escolha - 1]

    nome = input("Apelido da arma: ")
    cor = input("Cor customizavel: ")

    arma = {
        "tipo": tipo,
        "nome": nome,
        "cor": cor
    }
    armas.append(arma)

while True:
    print("\n--- Equipar ---")
    print(f"[1] {armas[0]['tipo']} - {armas[0]['nome']} - Cor: {armas[0]['cor']}")
    print(f"[2] {armas[1]['tipo']} - {armas[1]['nome']} - Cor: {armas[1]['cor']}")
    print("[0] Sair")

    option = input("Escolha sua arma: ")

    if option == "1":
        arma = armas[0]
        print("Você equipou", arma['tipo'] + ":", arma['nome'], "- Cor:", arma['cor'])
    elif option == "2":
        arma = armas[1]
        print("Você equipou", arma['tipo'] + ":", arma['nome'], "- Cor:", arma['cor'])
    elif option == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")
		
def menu():
    print("\n[0] Personagem")
    print("[1] Roleta Russa")
    print("[2] Ver inventario")
    print("[3] Creditos")
    print("[4] Conquistas em batalhas")
    print("[5] Finalizar")

vitorias = 0

while True:
    menu()
    option = input("Escolha sua opção: ")

    if option == "0":
    	personagem = input("\nQual será seu nome?:  ")
    	input(f"Seja bem vindo {personagem}, voce deve estar perguntando o que 'O que estou fazendo aqui'")
    	print("E eu estou aqui para explicar")
    
    if option == "1":
        import random
        print("Caindo no mapa... 1V1!")
        if len(armas) == 0:
            print("\nVoce esta sem armas! corre")
        else:
            minha_arma = armas[0]
            print(f"\nVoce caiu com {minha_arma['nome']}")
            vida_player = 110
            vida_inimigo = 110

        while vida_player > 0 and vida_inimigo > 0:
            print(f"\nSua vida: {vida_player} | Vida inimigo: {vida_inimigo}")
            input("Aperta ENTER pra atirar... ")
            dano_base = random.randint(10, 20)
            vida_inimigo -= dano_base
            print(f"Voce deu {dano_base} de dano!")
            if vida_inimigo <= 0:
                break
            dano_base = random.randint(10, 20)
            vida_player -= dano_base
            print(f"O inimigo te deu {dano_base} de dano!")

        if vida_inimigo <= 0:
            print("BOOYAH!")
            vitorias += 1
            print("Proxima partida")
        else:
            print("Voce morreu, tenta de novo!")

    elif option == "2":
        print("\n--- Inventario ---")
        for arma in armas:
            print(arma['nome'], "- Cor:", arma['cor'])

    elif option == "3":
        print("\nFeito por Kauã")
        print("Nao tem garantia kk")

    elif option == "4":
        if vitorias == 0:
            print("Sem vitorias, batalhe para ganhar")
        else:
            print(f"Voce tem {vitorias} vitorias")
            if vitorias >= 10:
                print("CONQUISTA: novato aprendendo")
            elif vitorias >= 5:
                print("CONQUISTA: primeiras 5 vitorias")
            elif vitorias >= 1:
                print("CONQUISTA: primeira vitoria!")

    elif option == "5":
        print("Valeu por usar, tchau")
        break

else:
	print("Essa opção não existe")
