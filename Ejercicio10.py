N = int(input("¿cuantos productos va a ingresar? "))
total = 0

for i in range(1, N + 1):
    precio = float(input(f"Ingrese el precio del producto {i}: "))
    total += precio
print(f"el total a pagar por {N} producto es: {total}")