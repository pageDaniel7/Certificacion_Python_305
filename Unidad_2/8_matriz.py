#creando una matriz
matriz=[
    [5,8,6],#Fila 1 x 3 columnas
    [3,9,4],#Fila 2 x 3 columnas
]
#Obteniendo el numero total de las filas y columnas
filas=len(matriz)
columnas=len(matriz[0])
#ciclo externo para los indices de las filas(i)
for i in range(filas):
    #Ciclo interno para los indices de las columnas
    for j in range(columnas):
        print(f"posicion[{i}[{j}]={matriz[i][j]}")
