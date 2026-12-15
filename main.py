import time, os, random

terminalClear = True
waitTime = 3

def clear():
    if terminalClear:
        os.system('cls' if os.name == 'nt' else 'clear')

def wait():
    time.sleep(waitTime)

#Dicionário de cores (Add)
cores = {
    "1": ("\033[0m", "Padrão (Branco/Cinza)"),
    "2": ("\033[32m", "Verde"),
    "3": ("\033[36m", "Ciano (Azul claro)"),
    "4": ("\033[33m", "Amarelo"),
    "5": ("\033[31m", "Vermelho"),
    "6": ("\033[35m", "Roxo / Magenta")
}

#Listas
p1Inv = []
p2Inv = []

def optionsMenu():
    global terminalClear, waitTime
    print("+-------------------------------+")
    print("|            OPÇÕES             |")
    print("+-------------------------------+")
    if terminalClear:
        print("[1] | Clear - Limpa o terminal após uma ação (Ativado)")
    else:
        print("[1] | Clear - Limpa o terminal após uma ação (Desativado)")
    print(f"[2] | Wait - Tempo de espera até a próxima mensagem (Atual: {waitTime})")
    print("[3] | Voltar")
    try:
        optionsChoice = int(input("O que alterar: "))
    except ValueError:
        optionsChoice = 0
    while optionsChoice not in [1, 2, 3]:
        optionsChoice = int(input("Escolha ação válida: "))

    if optionsChoice == 1:
        clear()
        if terminalClear:
            terminalClear = False
            print("Clear desativado.")
            print("-" * 50)
            wait()
            clear()
            optionsMenu()
        else:
            terminalClear = True
            print("Clear ativado.")
            print("-" * 50)
            wait()
            clear()
            optionsMenu()
        
    elif optionsChoice == 2:
        newWaitTime = float(input("Determine novo tempo de espera: "))
        waitTime = newWaitTime
        print(f"Novo tempo de espera determinado como {waitTime} segundos.")
        print("-" * 50)
        wait()
        clear()
        optionsMenu()
    elif optionsChoice == 3:
        clear()
        mainmenu()

def p1Menu():
    global p1Inv, p1
    clear()
    print("=" * 50)
    print("HP do Jogador 1: {p1hp}/{p1maxhp}")
    print("SP do Jogador 2: {p1sp}/{p1maxsp}")
    print("=" * 50)
    print(f"===================={p1} - Ação====================")
    p1Options = [1, 2, 3]
    if "id001" in p1Inv:
        print("[1] | Attack - Dano físico médio")
    if "id002" in p1Inv:
        print("[1] | Attack - Dano físico alto (2 SP)")
    if "id003" in p1Inv:
        print("[1] | Attack - Dano físico baixo")    
    if "id004" in p1Inv:
        print("[1] | Shoot - Dano médio à distância")
    print("[2] | Abilities - Menu de habilidades")
    print("[3] | Pass - Pula seu turno para recuperar SP.")
    p1Action = int(input("Escolha uma ação: "))

clear()
def mainmenu():
    global p1, p2
    print("+-------------------------------+")
    print("|          COOP - MENU          |")
    print("+-------------------------------+")
    print("|[1] | Iniciar jogo             |")
    print("|[2] | Opções                   |")
    print("|[3] | Conquistas               |")
    print("|[4] | Encerrar jogo            |")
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
                case _:
                    print("Item inválido! Selecione um item válido.\n")
                    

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
                case _:
                    print("Item inválido! Selecione um item válido.\n")
            print("+-------------------------------+")
            print("|       BATALHA INICIADA!       |")
            print("+-------------------------------+")
            wait()
            clear()
            p1Menu()
                    
        case 2:
            clear()
            optionsMenu()

        case 3:
            print("+-------------------------------+")
            print("|          CONQUISTAS           |")
            print("+-------------------------------+")
            print("|[!] Em breve                    |")
            print("+-------------------------------+")
            time.sleep(3)
            clear()
            mainmenu()

        case 4:
            print("Jogo encerrado.")
            print("+-------------------------------+")
            

mainmenu()