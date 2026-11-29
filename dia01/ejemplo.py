nombre = input("¿Cómo te llamas? ")          # input() SIEMPRE regresa str
noches = int(input("¿Cuántas noches? "))      # convertimos el texto a entero
precio = float(input("Precio por noche: "))   # y aquí a decimal

total = noches * precio
print(f"{nombre}, tu estancia cuesta ${total:.2f} MXN")
