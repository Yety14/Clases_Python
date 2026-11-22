print("Programa para la resolución de una ecuación de primer grado ax+b=0")
#pedimos los valores
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))
try:
    x=-b/a
    print("el resultado es ", x)
except:
    if b!=0:
        print("La ecuación no tiene solución")
    else:
        print("La ecuación tiene infinitas soluciones. Cualquier valor de x satisface la ecuacion")

print("\n\n")

def probar(valor):
    try:
        numero = int(valor)
        resultado = 100 / numero
        return resultado
    except ValueError as e:
        print(f"[ValueError] {e}")
    except ZeroDivisionError as e:
        print(f"[ZeroDivisionError] {e}")
    except TypeError as e:
        print(f"[TypeError] {e}")
    except:
        print("[Otro error] Algo inesperado pasó")

# Prueba 1: no es número
print("hola")
probar("hola")
# Prueba 2: es cero
print("0")
probar("0")
# Prueba 3: funciona
print("5")
probar("5")
# Prueba 4: None (TypeError)
print(None)  
probar(None)