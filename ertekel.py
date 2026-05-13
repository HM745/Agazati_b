def bekeres():
    print("I/A,B:")
    nap = input("\tHét napja:")
    ora = input("\tÓra neve:")
    ertekeles = int(input("Értékelés(0-5):"))
    if ertekeles < 0:
        ertekeles = int(input("Az értékelés nem lehet negatív! Adj meg egy új számot"))
    elif ertekeles > 5:
       ertekeles = int(input("Az értékelés nem lehet 5-nél nagyobb"))
    else:
        print("I/C:")
        print("\tKöszönjük a értékelést!")
    return print(f"\tÖsszefoglaló: {nap}, {ora}, {ertekeles} érték")