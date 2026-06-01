def invertir_cadena(cadena):
    if len(cadena) <= 1:
        return cadena
    return cadena[-1] + invertir_cadena(cadena[:-1])

print("Escriba la cadena a invertir:")
cadena = input()

resultado = invertir_cadena(cadena)
print("Cadena invertida:", resultado)