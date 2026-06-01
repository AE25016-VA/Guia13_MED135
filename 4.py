#Recursiva
def mcd_recursivo(a,b):
    if b==0:
        return a
    return mcd_recursivo(b, a % b)

#Iterativa
def mcd_iterativo(a,b):
    while b !=0:
        a, b=b, a%b
    return a

a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))

resultado_rec = mcd_recursivo(a, b)
resultado_it = mcd_iterativo(a, b)

print("MCD (recursivo):", resultado_rec)
print("MCD (iterativo):", resultado_it)