def suma_digitos(n):
    suma = 0
    while n > 0:
        digito = n % 10
        suma = suma + digito
        n = n // 10
    return suma

n = int(input("Ingrese un número entero: "))
resultado = suma_digitos(n)
print("La suma de los dígitos de", n, "es:", resultado)