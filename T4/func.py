def cuadrado(x):
    return x**2

print(cuadrado(4))

print("\n")
####################################################################
#Solucion 1
def es_mayor_de_edad(edad):
    print("Solucion 1")
    if edad < 18:
        resultado = False
    else:
        resultado = True
    return resultado

#Solucion 2
def es_mayor_de_edad(edad):
    print("Solucion 2")
    if edad < 18:
        return False
    else:
        return True

#Solucion 3
def es_mayor_de_edad(edad):
    print("Solucion 3")
    return edad>=18

print(es_mayor_de_edad(10))

print("\n")
####################################################################
def print_hola():
    print("hola")

print_hola()

print("\n")
####################################################################
def ultima_cifra(n):
    return n%10
"""
def ultima_cifra(n):
    print(n%10)
"""
a=ultima_cifra(10293)+1
print(a)

print("\n")
####################################################################
def show(n):
    print(n)
print(show(5))