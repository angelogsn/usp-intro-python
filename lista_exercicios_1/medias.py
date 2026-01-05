# ==========================================================
# Exercício - Média aritmética
# ----------------------------------------------------------
# Faça um programa em Python que receba quatro notas,
# calcule e imprima a média aritmética.
#
# Exemplo:
#
# Entrada:
# Digite a primeira nota: 4
# Digite a segunda nota: 5
# Digite a terceira nota: 6
# Digite a quarta nota: 7
#
# Saída:
# A média aritmética é 5.5
# ==========================================================


nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))
nota_4 = float(input("Digite a quarta nota: "))

media = (nota_1 + nota_2 + nota_3 + nota_4) / 4

print(f"A média aritmética é {media}")