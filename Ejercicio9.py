positivos = 0
negativos = 0
ceros = 0

for i in range(1,11): # Repite 10 veces
    numero = int(input(f"Ingrese el numero {i}: "))
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        ceros += 1
print(f"cantidad de positivos: {positivos}")
print(f"cantidad de negativos: {negativos}")
print(f"cantidad de ceros: {ceros}")