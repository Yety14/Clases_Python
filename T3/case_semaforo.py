color = "rojo"  #"rojo", "amarillo", "verde", "azul"

match color:
    case "rojo":
        print("Para")
    case "amarillo":
        print("Prepárate")
    case "verde":
        print("Avanza")
    case _:
        print("Color no válido")  

if color =="rojo":
    print("Para")
elif color=="amarillo":
    print("Prepárate")
elif color=="verde":
    print("Avanza")
else:
    print("Color no válido")


def compr_color(color):
    if color =="rojo":
        mens="Para"
    print("hola")
    if color=="amarillo":
        mens="Prepárate"
        print("adios")
    elif color=="verde":
        mens="Avanza"
    else:
        mens="Color no válido"
    return mens


print(compr_color("rojo"))