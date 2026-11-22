sumatorio=0
for i in range(1,11,+1):
    sumatorio+=i
    print(f'El sumatorio de los 10 primeros numeros es {sumatorio}')

print("\n")

sumatorio=0
for i in range(10,0,-1):
    sumatorio+=i
    print(f'El sumatorio de los 10 primeros numeros es {sumatorio}')


print("\n")
n=-1
while n<2:
    n=int(input('Dame un numero entero positivo y >1:'))

for divisor in range(2,n):
    cociente=n//divisor
    """
    print(f'{n} entre {divisor}',end=' ')
    print(f'es {cociente} con resto {n%divisor}')
    """
    print(f'{n} entre {divisor} es {cociente} con resto {n%divisor}')