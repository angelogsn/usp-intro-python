# ==========================================================
# Exercício - Quadrado: perímetro e área
# ----------------------------------------------------------
# Faça um programa em Python que receba (entrada de dados)
# o valor correspondente ao lado de um quadrado, calcule e
# imprima (saída de dados) seu perímetro e sua área.
#
# Observação: a saída deve estar no formato:
# "perímetro: x - área: y"
#
# Exemplo:
# Entrada:
# Digite o valor correspondente ao lado de um quadrado: 3
#
# Saída:
# perímetro: 12 - área: 9
# ==========================================================

lado = int(input("Digite o valor correspondente ao lado de um quadrado: "))

perimetro = 4 * lado
area = lado * lado 

print(f"perímetro: {perimetro} - área: {area}")

