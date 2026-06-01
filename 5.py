class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

def preorden(nodo):
    if nodo:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)

def inorden(nodo):
    if nodo:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)

def postorden(nodo):
    if nodo:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=" ")
#Árbol
raiz = Nodo("A")
raiz.izquierdo = Nodo("B")
raiz.derecho = Nodo("C")
raiz.izquierdo.izquierdo = Nodo("D")
raiz.izquierdo.derecho = Nodo("E")
raiz.derecho.derecho = Nodo("F")

print("Preorden:")
preorden(raiz)
print("\nInorden:")
inorden(raiz)
print("\nPostorden:")
postorden(raiz)
