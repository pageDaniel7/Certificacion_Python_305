import sys
if len(sys.argv) != 3:
   sys.exit("uso: python practica2.py NUMERO")
numero1 = float(sys.argv[1])
numero2 = float(sys.argv[2])
resultado=(numero1+numero2)
print(f"La suma de {numero1+numero2} es {resultado}")