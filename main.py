import time, os, random

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait():
    time.sleep(3)

#Listas
p1Inv = []
p2Inv = []

clear()
print("+-------------------------------+")
print("|          COOP - MENU          |")
print("+-------------------------------+")
print("[1] | Iniciar jogo")
print("[2] | Opções")
print("[3] | Conquistas")
print("[4] | Encerrar jogo")
print("+-------------------------------+")

escolha_menu = int(input("Selecione uma opção:"))

match escolha_menu:
    case 1:
        print("+-------------------------------+")
        print("Jogo iniciado")
        wait()

        clear()
        print("-" * 50)
        p1 = str(input("Nome do Jogador 1: "))
        print("[1] | Espada - Dano físico médio, chance de crítico")
        print("[2] | Machado duplo - Dano físico alto, custa energia")
        print("[3] | Adaga - Dano físico fraco, chance de atacar 2x")
        print("[4] | Arco e flecha - Dano à distância médio, perfura defesa")
        print("-" * 50)

        p1arma = int(input("Escolha sua arma: "))

        match p1arma:
            case 1:
                print(f"{p1} escolheu a Espada!")
                p1Inv.append("id001")
                print("-" * 50)
                wait()
                clear()
            case 2:
                print(f"{p1} escolheu o Machado!")
                p1Inv.append("id002")
                print("-" * 50)
                wait()
                clear()
            case 3:
                print(f"{p1} escolheu a Adaga!")
                p1Inv.append("id003")
                print("-" * 50)
                wait()
                clear()
            case 4:
                print(f"{p1} escolheu o Arco!")
                p1Inv.append("id004")
                print("-" * 50)
                wait()
                clear()

        print("-" * 50)
        p2 = str(input("Nome do Jogador 2: "))
        print("-" * 50)
        print("[1] | Espada - Dano físico médio, chance de crítico")
        print("[2] | Machado duplo - Dano físico alto, custa energia")
        print("[3] | Adaga - Dano físico fraco, chance de atacar 2x")
        print("[4] | Arco e flecha - Dano à distância médio, perfura defesa")
        print("-" * 50)

        p2arma = int(input("Escolha sua arma: "))

        match p2arma:
            case 1:
                print(f"{p2} escolheu a Espada!")
                p2Inv.append("id001")
                print("-" * 50)
                wait()
                clear()
            case 2:
                print(f"{p2} escolheu o Machado!")
                p2Inv.append("id002")
                print("-" * 50)
                wait()
                clear()
            case 3:
                print(f"{p2} escolheu a Adaga!")
                p2Inv.append("id003")
                print("-" * 50)
                wait()
                clear()
            case 4:
                print(f"{p2} escolheu o Arco!")
                p2Inv.append("id004")
                print("-" * 50)
                wait()
                clear()
