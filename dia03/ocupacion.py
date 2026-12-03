#Con un for, pide las habitaciones ocupadas de los 7 días ("Día 1: ", "Día 2: ", …).
#Cada dato debe ser un número entre 0 y 120; si no, lo vuelve a pedir (un while dentro del for).
#Al final muestra:
#Total de habitaciones-noche vendidas
#Promedio diario de habitaciones ocupadas
#Porcentaje de ocupación promedio
#El día con mayor ocupación y cuántas habitaciones tuvo
#Cuántos días pasaron del 80% de ocupación
total_habitaciones = []
dia_de_mayor_ocupacion = 0
mayor_numero_de_habitaciones =0
dias_de_ocupacion_alta =0

for dia in range(1,8):
    
    while True:
        
        try:
            habitaciones_ocupadas = int(input(f"Cuantas habitaciones se ocuparon hoy dia {dia}:"))
        except ValueError:
            print("Escribe un numero no letras porfavor")
            continue
        if 0 <= habitaciones_ocupadas <= 120:
            break
        print("Cantidad invalida")
    total_habitaciones.append(habitaciones_ocupadas)

for dias in total_habitaciones:  
    if (dias*80)/100>=80:
        dias_de_ocupacion_alta = dias_de_ocupacion_alta+ 1
            
    

mayor_numero_de_habitaciones = max(total_habitaciones)
dia_de_mayor_ocupacion = total_habitaciones.index(mayor_numero_de_habitaciones)+1
promedio = sum(total_habitaciones)/7
porcentaje_promedio = (promedio/120)*100
print(f"El total de habitaciones es de : {sum(total_habitaciones)} habitaciones")
print(f"El promedio es de : {promedio:.2f} habitaciones")
print(f"El porcentaje promedio de ocupacion es de : {porcentaje_promedio:.2f}% porciento")
print(f"El dia de mayor ocupacion es el dia {dia_de_mayor_ocupacion} con {mayor_numero_de_habitaciones} habitaciones")
print(f"La cantidad con una ocupacion de 80% o mas fueron {dias_de_ocupacion_alta} dias")