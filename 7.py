#Recursiva
def suma_recursiva(n):
    if n == 0:
        return 0
    return n + suma_recursiva(n-1)

#Iterativa
def suma_iterativa(n):
    acumulador = 0
    while n > 0:
        acumulador += n
        n -= 1
    return acumulador

n = int(input("Ingrese un número: "))

resultado_rec = suma_recursiva(n)
resultado_it = suma_iterativa(n)

print("Suma recursiva:", resultado_rec)
print("Suma iterativa:", resultado_it)