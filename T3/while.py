cont=0
while cont<=10:
    print(cont)
    cont+=1
    break
else:
    print("Hemos llegado a 10")

opcion = ''
while opcion != "a" and opcion != "b" and opcion != "c":
    print('\tEscoge una opción: ')
    print('\t\ta) Calcular diámetro.')
    print('\t\tb) Calcular perímetro.')
    print('\t\tc) Calcular área.')
    opcion = input('\tTeclea a, b o c y pulsa return: ')