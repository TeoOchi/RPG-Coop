import time, os, random

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait():
    time.sleep(3)

def p1menu():
    print("+-------------------------------------------+")
    print("|               MENU JOGADOR 1              |")
    print("+-------------------------------------------+")
    print("|[1] | Basic attack - Ataque básico         |")
    print("|[2] | Abilities - Menu de habilidades      |")
    print("|[3] | Pass - Pula seu turno e restaura SP  |")
    print("+-------------------------------------------+")

    escolha_p1menu = int(input("Selecione sua ação:"))

    match escolha_p1menu:
        
        case 1:
            print("Ataque básico selecionado")
        
        case 2:
            print("Menu de habilidades selecionado")
        
        case 3:
            print("Seu turno foi pulado (+10 SP)")

def p1abilities_menu():
    print("+--------------------------------------------------------+")
    print("|                MENU DE HABILIDADES                     |")
    print("+--------------------------------------------------------+")
    if "id001" in p1Inv:
        print("|[1] | X-Slash - Golpe com chance de acertar 2 vezes     |")
        print("|[2] | Parry - Reflete completamente o dano sofrido      |")
    if "id002" in p1Inv:
        print("|[1] | Chop - Ataque pesado com chance de Stun           |")
        print("|[2] | Charge - Sacrifica 35 HP para dobrar o dano")
    if "id003" in p1Inv:
        print("|[1] | Stab - Esfaqueia o inimigo. Chance de Sangramento |")
        print("|[2] | Smoke Bomb - Aumenta chance de esquiva para p1/p2 |")
    if "id004" in p1Inv:
        print("|[1] | Pierce - Tiro carregado que perfura defesa        |")
        print("|[2] | Mark Target - Revela ponto fraco, aumentando dano |")
    print("+--------------------------------------------------------+")

def p2abilities_menu():
    print("\033[31m+--------------------------------------------------------+")
    print("|                MENU DE HABILIDADES                     |")
    print("+--------------------------------------------------------+")
    if "id001" in p2Inv:
        print("|[1] | X-Slash - Golpe com chance de acertar 2 vezes     |")
        print("|[2] | Parry - Reflete completamente o dano sofrido      |")
    if "id002" in p2Inv:
        print("|[1] | Chop - Ataque pesado com chance de Stun           |")
        print("|[2] | Charge - Sacrifica 35 HP para dobrar o dano")
    if "id003" in p2Inv:
        print("|[1] | Stab - Esfaqueia o inimigo. Chance de Sangramento |")
        print("|[2] | Smoke Bomb - Aumenta chance de esquiva para p1/p2 |")
    if "id004" in p2Inv:
        print("|[1] | Pierce - Tiro carregado que perfura defesa        |")
        print("|[2] | Mark Target - Revela ponto fraco, aumentando dano |")
    print("+--------------------------------------------------------+\033[0m")

#Listas
p1Inv = []
p2Inv = []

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