#ciclo esterno para el nmero de la base en la tabla 
for i in range(1,4):
    print(f"---Tabla del {i}")
    #Ciclo innterno para multiplicar del 1 al 10
    for j in range(1,11):  
    #1(i) x (j)=1
        print(f"{i} X {j} = {i*j}")
    print("AQUI TERMINA LA TABLA DEL {i}")