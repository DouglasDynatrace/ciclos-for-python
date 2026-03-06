suma = 0
for i in range(1, 6): #Repite 5 veces
    nota = float(input(f"Ingrese la nota {i}: "))
    suma += nota
promedio = suma / 5
print(f"El promedio de las 5 notas es: {promedio}")