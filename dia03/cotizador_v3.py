#Cada dato se vuelve a pedir hasta que sea válido, con su mensaje de error y usando while:
#tipo: solo estandar, deluxe o suite
#noches: número mayor a 0 (y si escriben letras, que no truene)
#huéspedes: número entre 1 y la capacidad de esa habitación
#socio: solo s o n
#Al final pregunta "¿Otra cotización? (s/n)". Con s, todo el programa se repite desde el principio. Con n, imprime "¡Gracias por cotizar con nosotros!" y termina.
#try:
        #noches = int(input("Noches: "))
#except ValueError:
        #print("Escribe un número, no letras")
    #continue 
cotizacion = True
while cotizacion:

    while True:  
        tipo_de_habitacion = input("Cual es el tipo de habitacion?").strip().lower()
        if tipo_de_habitacion in ("estandar", "deluxe","suite", "junior"):
            break
        print("tipo invalido")

    if tipo_de_habitacion == "estandar":
            precio_por_noche = 2500
            capacidad_maxima = 3
    elif tipo_de_habitacion == "deluxe":
            precio_por_noche = 3800
            capacidad_maxima = 3
    elif tipo_de_habitacion == "suite":                                           # solo puede ser suite
            precio_por_noche = 6000
            capacidad_maxima = 4
    elif tipo_de_habitacion == "junior":
            precio_por_noche = 3200
            capacidad_maxima = 2
    while True:
            try:
                cantidad_de_noches = int(input("Número de noches: "))
            except ValueError:                          # escribieron letras
                print("Escribe un número, no letras")
                continue                                # vuelve al inicio del while
            if 0 < cantidad_de_noches <=30:
                break
            print("Debe ser mayor a 0 y menor a 30")
    while True:
            try:
                cantidad_de_huespedes = int(input("Número de huéspedes: "))
            except ValueError:
                print("Escribe un número, no letras")
                continue
            if 1 <= cantidad_de_huespedes <= capacidad_maxima:
                break
            print(f"Máximo {capacidad_maxima} huéspedes (mínimo 1)")
    while True:
            verificacion_de_socio = input("¿Es socio? (s/n): ").strip().lower()
            if verificacion_de_socio in ("s", "n"):
                break
            print("Escribe s o n")
    if cantidad_de_huespedes > 2:
            pago_total = (precio_por_noche + 600 * (cantidad_de_huespedes - 2)) * cantidad_de_noches
    else:
        pago_total = precio_por_noche * cantidad_de_noches
    if cantidad_de_noches >= 7:
                pago_total = pago_total - pago_total * 10 / 100
    if verificacion_de_socio == "s":
                pago_total = pago_total - pago_total * 5 / 100
    print(f"El pago total sería de ${pago_total:,.2f}")

    otra_cotizacion = input("¿Otra cotización? (s/n): ").strip().lower()
    if otra_cotizacion != "s":
            print("¡Gracias por cotizar con nosotros!")
            cotizacion = False                                     