#El programa pide: total de la cuenta en MXN, porcentaje de propina, número de personas y tipo de cambio del dólar.
#Debe mostrar: la propina, el total con propina y cuánto paga cada persona en MXN y en USD, con 2 decimales.


total_cuenta = float(input("Total de la cuenta en MXN: "))         
porcentaje_de_propina = int(input("Porcentaje de propina: "))     
numero_de_personas = int(input("Numero de personas: "))   
cambio_dolar = float(input("Tipo de cambio del dolar: "))  

if numero_de_personas <= 0:
    print ("numero_de_personas invalido debe ser mayor a 0")
else:
    propina = (total_cuenta * porcentaje_de_propina)/100
    total_con_propina = total_cuenta + propina
    pago_por_persona = total_con_propina/numero_de_personas
    pago_por_persona_en_dolares = pago_por_persona /cambio_dolar
    total_dies_porciento = total_cuenta+(total_cuenta *10)/100
    total_quince_porciento = total_cuenta+(total_cuenta *15)/100
    total_viente_porciento = total_cuenta+(total_cuenta *20)/100
    print(f"La propina es de ${propina:.2f} MXN")
    print(f"El total con propina es de ${total_con_propina:.2f} MXN")
    print(f"El total con propina de 10% es de ${total_dies_porciento:.2f} MXN")
    print(f"El total con propina de 15% es de ${total_quince_porciento:.2f} MXN")
    print(f"El total con propina de 20% es de ${total_viente_porciento:.2f} MXN")
    print(f"Pago por persona: ${pago_por_persona:.2f} MXN")
    print(f"Pago por persona en dolares: ${pago_por_persona_en_dolares:.2f} USD")

