# Lista vs Tupla
l = [10, 20, 30]
t = (10, 20, 30)

print(l, type(l))
print(t, type(t))

print("\n")
####################################################################
x = (5)
y = (5,)
z = [5]

print(x, type(x))
print(y, type(y))
print(z, type(z))

print("\n")
####################################################################
# Mutabilidad (lista SI, tupla NO)
l = [1, 2, 3]
l[0] = 99
l.append(4)
l.pop(1)
print(l)

t = (1, 2, 3)
#t[0] = 99
#t.append(4)
t = t + (4,)    # crea una tupla nueva
print(t)

print("\n")
####################################################################
#Solucion 1 (misma referencia)
a = [1, 2]
b = a
b.append(3)
print("Sin copy:", a, b)

#Solucion 2 (copia independiente)
a = [1, 2]
b = a.copy()
b.append(3)
print("Con copy:", a, b)

"""
#Con tuplas no se puede mutar, al hacer + se crea otra nueva
t1 = (1, 2)
t2 = t1
t2 = t2 + (3,)
print(t1, t2)
"""

print("\n")
####################################################################
# sort() vs sorted()
l = [3, 1, 2]
print(sorted(l), l)   # sorted devuelve una lista nueva, no cambia l
l.sort()              # sort modifica l y devuelve None
print(l)

t = (3, 1, 2)
#t.sort()             # Error: las tuplas no tienen .sort()
print(sorted(t))      # OJO: sorted() siempre devuelve una LISTA

print("\n")
####################################################################
# Funciones que devuelven varios valores (devuelven una tupla)
def min_max(datos):
    return min(datos), max(datos)

res = min_max([4, 9, 2, 7])
print(res, type(res))

minimo, maximo = min_max([4, 9, 2, 7])
print(minimo, maximo)

# Intercambio de variables
a, b = 10, 20
a, b = b, a
print(a, b)

print("\n")
####################################################################
# Convertir entre tupla y lista para "modificar" una tupla
t = ("L", "M", "J")
aux = list(t)
aux.insert(2, "X")
t = tuple(aux)
print(t)

# Tupla con una lista dentro
t_mix = (1, [10, 20])
#t_mix[0] = 9         # Error: la tupla es inmutable
t_mix[1].append(30)   # La lista de dentro SI es mutable
print(t_mix)