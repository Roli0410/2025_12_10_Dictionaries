"""2. Feladat
Írj egy programot, amely szótárban tárolja egy macska nevét, korát.
A felhasználónak legyen lehetősége megváltoztatni az egyik tárolt adatot.
A program írja ki a felhasználó választása alapján az egyik adatot,
kérdezze meg, mire módosítsa, végül írja ki a képernyőre a frissített adatszerkezetet!"""

nev = input("Add meg a macska nevét! ")
kor = input("Add meg a macska korát! ")

macska = {
    "nev": nev,
    "kor": kor
}

print(macska["nev"])
print(macska["kor"])

valasztas_1 = input("Meg szeretnéd változtatni a nevét vagy a korát? (i/n) ")
if valasztas_1 == "i":
    valasztas_2 = input("Melyiket? (név/kor)")
    if valasztas_2 == "név":
        ujnev = input("Add meg a macska igazi nevét! ")
        macska["nev"] = ujnev
        print(f"A macska igazi neve: {macska["nev"]}")
    if valasztas_2 == "kor":
        ujkor = input("Add meg a macska igazi korát! ")
        macska["kor"] = ujkor
        print(f"A macska igazi kora: {macska["kor"]}")
if valasztas_1 == "n":
    print("Puszi a pocidra")

for kulcs, ertek in macska.items():
    print(f"{kulcs}, {ertek}")