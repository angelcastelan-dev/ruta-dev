




lista_habitaciones= []

while True:
    habitacion = input("Escriba el numero de habitacion a registrar: ").strip().lower()
    if habitacion == "fin":
        break
    if habitacion in lista_habitaciones:
        print("Esta habitacion ya esta registrada")
        continue
    else:
        lista_habitaciones.append(habitacion)
    
    ordenada = sorted(lista_habitaciones)
print(f"Habitaciones en mantenimiento {ordenada}")
    
    

