# 1. Pedir los 4 datos
tipo = input("Tipo de habitación (estandar, deluxe o suite): ").strip().lower()
noches = int(input("Número de noches: "))
huespedes = int(input("Número de huéspedes: "))
socio = input("¿Es socio del programa de lealtad? (s/n): ").strip().lower()

# 2. Según el tipo, asignar precio_por_noche y capacidad_maxima
if tipo == "estandar" or tipo == "estándar":
    precio_por_noche = 2500
    capacidad_maxima = 3
    tipo_valido = True
elif tipo == "deluxe":
    precio_por_noche = 3800
    capacidad_maxima = 3
    tipo_valido = True
elif tipo == "suite":
    precio_por_noche = 6000
    capacidad_maxima = 4
    tipo_valido = True
else:
    tipo_valido = False

# 3. Validar todo en una sola cadena
if not tipo_valido:
    print("Error: Tipo de habitación inválido. Debe ser estandar, deluxe o suite.")
elif noches <= 0:
    print("Error: El número de noches debe ser mayor a 0.")
elif huespedes <= 0:
    print("Error: El número de huéspedes debe ser mayor a 0.")
elif huespedes > capacidad_maxima:
    print(f"Error: La capacidad máxima para la habitación {tipo} es de {capacidad_maxima} huéspedes.")
elif socio not in ("s", "n"):
    print("Error: Respuesta de socio inválida. Ingresa 's' para sí o 'n' para no.")
else:
    # Calcular una sola vez y mostrar el total
    huespedes_extra = max(0, huespedes - 2)
    costo_noche_total = precio_por_noche + (huespedes_extra * 600)
    subtotal = costo_noche_total * noches

    # Descuento por 7 noches o más (10%)
    if noches >= 7:
        subtotal *= 0.90

    # Descuento adicional por socio (5% sobre el monto ya descontado)
    if socio == "s":
        subtotal *= 0.95

    print(f"\nEl total a pagar por la estadía es: ${subtotal:,.2f}")