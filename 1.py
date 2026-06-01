def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base*potencia(base, exponente-1)

print("Escriba el número a ponteciar")
base = int(input("Número base: "))
exponente = int(input("Número exponente: "))

resultado = potencia(base, exponente)
print("Resultado:", resultado)