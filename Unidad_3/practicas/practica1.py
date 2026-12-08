#definir texto base con {}
plantilla="{}|edad|{:.2f}|peso|{:.2f}"
cliente="Daniel"
edad=20
peso=50
expresion=plantilla.format(cliente,edad,peso)
print(expresion)