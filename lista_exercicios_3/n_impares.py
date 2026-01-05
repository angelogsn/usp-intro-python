n = int(input("Digite o valor de n: "))

contador = 0
numero = 1

while contador < n:
    if numero % 2 != 0:
        print(numero)
        contador += 1
    numero += 1