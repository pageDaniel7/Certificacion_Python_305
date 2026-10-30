colores=["Azul","Morado","rojo","Amarillo","Verde"]
color=input("Ingresa el color: ")#naranja
encontrado=False
for contador in colores:
    print(contador)
    #Si el color actual es "Rojo",detener el bucle
    if contador==color:
        print("Color encontrado! Saliendo del bucle")
        encontrado=True
        break
if encontrado != color:
    print("El color,",color,"no se encontro")

    
