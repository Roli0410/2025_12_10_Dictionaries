ures_szotar = {}

szemely = {"nev": "Roli Muller",
"kor": 25,
#"telefon": "0670"
"varos": "Csengele"}

#kiiratás a kulcsok alapján
print(szemely["nev"])
print(szemely["kor"])
print(szemely.get("kor"))

# print(szemely["telefon"])
print(szemely.get("telefon", "Nincs a szótárban a kulcs"))

#érték megváltoztatása
szemely["kor"] = 26
print(szemely["kor"])

#kulcs értékpár hozzáadása
szemely["neme"] = "férfi"
print(szemely["neme"])


#kulcs értékpár törlése
print(szemely["varos"])
del szemely["varos"]
print(szemely.get("varos", "Nincs a szótárban a kulcs"))

#in operator
if "nev" in szemely:
    print("A keresett kulcs megtalálható a szótárban")

if "bankszamla" not in szemely:
    print("A keresett kulcs nem található")

#kulcs érték párok elérése
for kulcs, ertek in szemely.items():
    print(f"{kulcs}, {ertek}")
