palabra = input("Ingresa una palabrs: ")
vocales = "aeiouAEIOU" #Incluimos mayusculas tambien
contador = 0
for letra in palabra:
    if letra in vocales:
        contador += 1

print(f"La palabra '{palabra}' tiene {contador} vocal(es).")