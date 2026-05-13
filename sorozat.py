import random

def sorsolas():
    szamok = []
    for i in range(8):
        veletlen = random.randint(-100, 859)
        szamok.append(veletlen)
    return szamok

def elvalasztas(szamok):
    for i in range(len(szamok)):
        if i == len(szamok)-1:
            print(szamok[i], end="")
        else: 
            print(szamok[i], end=";")

def tizzel_oszthatok_szamok(szamok):
    db = 0
    for i in range(len(szamok)):
        if szamok[i] % 10 == 0:
            db +=1 
    return print(f"\tTizzel oszthatók száma:{db}")

def teljes():
    szamok = sorsolas()
    print("II/A, B, C:")
    elvalasztas(szamok)
    print("\nII/D, E:")
    tizzel_oszthatok_szamok(szamok)