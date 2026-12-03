ocupacion = [80, 95, 110, 120, 100, 60, 70]
#  índice:    0   1    2    3    4   5   6

print(ocupacion[0])    # 80   ← el primero es el 0, igual que en C++
print(ocupacion[3])    # 120
print(ocupacion[-1])   # 70   ← índice negativo = desde el final (esto no existe en C++)
print(len(ocupacion))  # 7    ← cuántos elementos tiene

total =0
for habitaciones in ocupacion:
    if habitaciones*80/100 >=80:
        print(habitaciones)
        total = total +1
        print(total)
        #imprime cada valor, uno por vuelta

  # [60, 70, 80, 95, 100, 110, 120] ← ordenada