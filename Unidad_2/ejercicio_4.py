promedio=[9,10,6,5,7]
#1. Encontrar el promedio mas bajo usando ciclo for
#Suponemos que inicialmente el promedio mas bajo es el primer elemento
promedio_bajo=promedio[0]
promedio_alto=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
    elif contador>promedio_alto:
        promedio_alto=contador
print(promedio_bajo)
print(promedio_alto)
    
