import time, os, random

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait():
    time.sleep(3)

#Listas
p1Inv = []
p2Inv = []

print("-" * 50)
p1 = str(input("Nome do Jogador 1: "))
print("[1]-Espada")
print("[2]-Machado duplo")
print("[3]-Adaga")
print("[4]-Arco e flecha")

p1arma = int(input("Escolha sua arma:"))

match p1arma:
    case 1:
        print(f"{p1} escolheu a espada")
        p1Inv.append("id001")
    case 2:
        print(f"{p1} escolheu o machado duplo")
        p1Inv.append("id002")
    case 3:
        print(f"{p1} escolheu a adaga")
        p1Inv.append("id003")
    case 4:
        print(f"{p1} escolheu o arco e flecha")
        p1Inv.append("id004")

print("-" * 50)
p2 = str(input("Nome do Jogador 2: "))
print("-" * 50)
print("[1]-Espada")
print("[2]-Machado duplo")
print("[3]-Adaga")
print("[4]-Arco e flecha")
print("-" * 50)

p2arma = int(input("Escolha sua arma:"))

match p2arma:
    case 1:
        print(f"{p2} escolheu a espada")
        p1Inv.append("id001")
    case 2:
        print(f"{p2} escolheu o machado duplo")
        p1Inv.append("id002")
    case 3:
        print(f"{p2} escolheu a adaga")
        p1Inv.append("id003")
    case 4:
        print(f"{p2} escolheu o arco e flecha")
        p1Inv.append("id004")

