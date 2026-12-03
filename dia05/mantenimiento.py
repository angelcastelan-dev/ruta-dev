




lista_habitaciones= []

while True:
    habitacion = int(input("Escriba el numero de habitacion a registrar: "))

    if habitacion in lista_habitaciones:
        print("Esta habitacion ya esta registrada")
        continue
    else:
        lista_habitaciones.append(habitacion)
        
    total_habitaciones = sum(lista_habitaciones)
    sorted(lista_habitaciones)
    print(f"Habitaciones en mantenimiento {lista_habitaciones}")
    final = input("Quiere terminar el registro? s para si / cualquier otra cosa dejara el registro :").strip().lower()
    if final == 's':
        break
    

