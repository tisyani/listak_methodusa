"""
A program generáljon 10 darab véletlenszámot [1;3] intervallumon, ezeket tárolja egy listában, a lista tartalmát írja ki a képernyőre! 
A felhasználónak legyen lehetősége megadni egy számot [1;3] intervallumon, és a program törölje ennek a számnak valamennyi előfordulását a listából, 
majd írja ki a módosított listát a képernyőre!
"""
import random
szamok= [random.randint(1, 3) for i in range (10)]
uj_lista= []

print (szamok)

szam = int(input("Adj meg egy számot 1 és 3 között: "))

szamok = [elem for elem in szamok if elem != szam]

print("Módosított lista: ", szamok)