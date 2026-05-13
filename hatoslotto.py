import osztaly

def beolvasas():
    with open("huzasok.txt", "r", encoding="utf-8") as file:
        sorok = file.readlines()
    file.close()
    return sorok

def obj_lista(sorok:list) -> list[osztaly.Huzas]:
    adatok = []
    # 0..... 9612 sorok, in range ezt hossza létre
    for sor in range(1, len(sorok)): 
        sor = sorok[sor].strip() # Eltávolítja a sorvégi karaktereket, ebben az esetben: \n
        tulajdonsagok = sor.split("@") # Eltávolítja a sor elején és végén található "@" karaktereket
        #[9612,2026,12,32]
        huzas = osztaly.Huzas(
                tulajdonsagok[0],
                tulajdonsagok[1],
                tulajdonsagok[2],
                tulajdonsagok[3]
            )
        
        adatok.append(huzas)
        
    return adatok

def huzasok(adatok:list[osztaly.Huzas]):
    # osztály első attributumát visszaadni, ez a húzás szám
    # utolso_huzas = adatok[-1]
    # huzasok_szama = utolso_huzas.huzas

    # return (f"A húzások száma: {huzasok_szama}")

    legnagyobb_huzas = 0
    for peldany in adatok:
        if peldany.huzas > legnagyobb_huzas:
            legnagyobb_huzas = peldany.huzas
    return (f"A húzások száma: {legnagyobb_huzas}")

def atlag_huzas(adatok:list[osztaly.Huzas]):
    osszeg = 0
    darab = 0
    for peldany in adatok:
        if peldany.het == 43:            
            osszeg += peldany.szam
            darab = darab + 1
            atlag = osszeg / darab

    return (f"A 43. héten húzott számok átlaga: {round(atlag,2)}")


def elso_legnagyobb_huzas_szam(adatok:list[osztaly.Huzas]):
    legnagyobb_szam = 0
    for peldany in adatok:
        if peldany.szam > legnagyobb_szam:
            legnagyobb_szam = peldany.szam
            ev = peldany.ev
            het = peldany.het
            huzas_szama = peldany.huzas
    return (f"Az első legnagyobb kihúzott szám értéke: {legnagyobb_szam}, {ev}-ben, {het}-en húzták ki, ez volt a {huzas_szama}. húzás.")


def teljes():
    sorok = beolvasas()
    adatok = obj_lista(sorok)
    huzasok_szama = huzasok(adatok)
    huzas_szamok_atlaga = atlag_huzas(adatok)
    elso_legnagyobb_szam = elso_legnagyobb_huzas_szam(adatok)
    print("II/A, B, C:")
    print(f"\t{huzasok_szama}")
    print("III/C:")
    print(f"\t{huzas_szamok_atlaga}")
    print("III/D:")
    print(f"\t{elso_legnagyobb_szam}")