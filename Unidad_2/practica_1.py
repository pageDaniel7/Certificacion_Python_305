alumnos=[]
cantidad=int(input("¿Cuantos alumnos quieres agregar?"))
for contador in range(cantidad):
    nombres=input(f"Ingresa los nombres{contador+1}")
    alumnos.append(nombres)
print("\nTu lista de alumnos:")



promedios=[5,9,2,8,1,7,3,10,4]
cantidad=int(input("¿Cuantos promedios quieres agregar?"))
for contador in range(cantidad):
    calificaciones=input(f"Ingresa las  calificaciones{contador+1}")
    promedios.append(calificaciones)
print("\nTu lista de promedios:")

#1. Encontrar el promedio mas bajo usando ciclo for
#Suponemos que inicialmente el promedio mas bajo es el primer elemento
promedio_bajo=promedios[0]
promedio_alto=promedios[0]
for contador in promedios:
    if contador<promedio_bajo:
        promedio_bajo=contador
    elif contador>promedio_alto:
        promedio_alto=contador
print(promedio_bajo)
print(promedio_alto)
print(alumnos+promedios)