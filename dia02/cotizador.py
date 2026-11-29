#El programa pide: tipo de habitación (estandar, deluxe o suite), número de noches, número de huéspedes 
# y si es socio del programa de lealtad (s/n).

#Reglas del hotel:

#Precios por noche: estándar $2,500, deluxe $3,800, suite $6,000.
#Capacidad máxima: estándar y deluxe 3 huéspedes, suite 4.
#Cada huésped arriba de 2 paga $600 extra por noche.
#7 noches o más → 10% de descuento.
#Socio → 5% de descuento adicional, aplicado después del 10%.
#Si el tipo no existe, las noches son 0 o menos, o se excede la capacidad → muestra un mensaje de error claro y no calcules nada.




# 1. Pedir los 4 datos

# 2. Según el tipo, asignar precio_por_noche y capacidad_maxima
#    if estandar / elif deluxe / elif suite / else → algo que marque "tipo inválido"

# 3. Validar TOdo en una sola cadena:
#    if tipo inválido → error
#    elif noches <= 0 → error
#    elif huéspedes <= 0 → error
#    elif huéspedes > capacidad → error
#    elif socio no es s ni n → error
#    else:
#        calcular UNA sola vez y mostrar el total


tipo_de_habitacion = input("Cual es el tipo de habitacion?").strip().lower()
numero_de_noches = int(input("Cuantas noches de estancia?"))
numero_de_huespedes = int(input("Cuantos se van a hospedar"))
verificacion_de_programa_de_socios = input("Es socio de nuestro programa de lealtad ? (s para si/n para no)").strip().lower()
pago_total = 0

if tipo_de_habitacion=="estandar" :
    capacidad_maxima = 3
    precio_por_noche = 2500


elif tipo_de_habitacion == "deluxe":
    capacidad_maxima = 3
    precio_por_noche = 3800


elif tipo_de_habitacion == "suite":
    capacidad_maxima = 4
    precio_por_noche = 6000

else:
    tipo_de_habitacion = "invalido"
    
if tipo_de_habitacion =="invalido":
    print("ingrese un tipo de habitacion valido")
elif numero_de_noches <= 0:
    print("El numero de noches debe ser mayor a 0")
elif numero_de_huespedes <= 0:
    print("El numero de huespedes debe ser mayor a 0")
elif numero_de_huespedes > capacidad_maxima:
    print(f"El numero maximo de huespedes es de :{capacidad_maxima}")
elif verificacion_de_programa_de_socios not in ("s", "n"):
    print("Escriba si o  no porfavor")
else:
    if numero_de_huespedes > 2 :
        pago_total = (precio_por_noche + (600*(numero_de_huespedes-2)))*numero_de_noches
    else:
        pago_total = precio_por_noche * numero_de_noches
    if numero_de_noches >= 7 :
        pago_total = pago_total-(pago_total*10)/100
    if verificacion_de_programa_de_socios == "s":
        pago_total = pago_total-(pago_total*5)/100
    print(f"El pago total seria de ${pago_total:,.2f}")






    