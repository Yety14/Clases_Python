# Crear una matriz (lista de listas) y acceder
m = [
    [1, 2, 3],
    [4, 5, 6]
]

print(m)
print("Fila 0:", m[0])
print("Elemento (1,2):", m[1][2])
print("Filas:", len(m), "Columnas:", len(m[0]))

print("\n")
####################################################################
#Forma mala (todas las filas apuntan a la misma lista)

print("mal")
m_mal = [[0] * 3] * 3
m_mal[0][1] = 99
print(m_mal)

print("\n")
print("bien")
#Forma buena 1
m = []
for i in range(3):
    fila = []
    for j in range(3):
        fila.append(0)
    m.append(fila)

m[0][1] = 99
print(m)

print("\n")
####################################################################
def mostrar(m):
    for fila in m:
        for elem in fila:
            print(f"{elem:4d}", end="")
        print()

m = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
mostrar(m)

print("\n")
####################################################################
# Recorrer por filas vs por columnas
print("Por filas:")
for i in range(len(m)):
    for j in range(len(m[0])):
        print(m[i][j], end=" ")

print("\nPor columnas:")
for j in range(len(m[0])):
    for i in range(len(m)):
        print(m[i][j], end=" ")
print()

print("\n")
####################################################################
def suma_matriz(m):
    total = 0
    for fila in m:
        for x in fila:
            total += x
    return total

print("Suma total:", suma_matriz(m))

def suma_por_filas(m):
    res = []
    for fila in m:
        res.append(sum(fila))
    return res

print("Suma por filas:", suma_por_filas(m))

print("\n")
####################################################################
def buscar(m, objetivo):
    for fila in range(len(m)):
        for col in range(len(m[fila])):
            if m[fila][col] == objetivo:
                return fila, col
    return None

print("Posición del 6:", buscar(m, 6))
print("Posición del 99:", buscar(m, 99))

# Copia
#copia = m.copy()
copia = [fila.copy() for fila in m]
copia[0][0] = 999
print("Original[0][0]:", m[0][0], "Copia[0][0]:", copia[0][0])