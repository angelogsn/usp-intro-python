# ==========================================================
# Exercício - Mensagem da fatura
# ----------------------------------------------------------
# Uma empresa de cartão de crédito envia suas faturas por email
# com a seguinte mensagem:
#
# Olá, Fulano de Tal
# A sua fatura com vencimento em 9 de Janeiro no valor de R$ 350,00 está fechada.
#
# Escreva um programa que receba (entrada de dados através do teclado)
# o nome do cliente, o dia de vencimento, o mês de vencimento e o valor
# da fatura e imprima (saída de dados) a mensagem com os dados recebidos,
# no mesmo formato da mensagem acima.
#
# Observações:
# - A saída deve ser impressa em duas linhas.
# - Como não é preciso realizar cálculos, o valor pode ser tratado como texto.
#
# Exemplo:
# Entrada:
# Digite o nome do cliente: Fulano de Tal
# Digite o dia de vencimento: 9
# Digite o mês de vencimento: Janeiro
# Digite o valor da fatura: 350,00
#
# Saída:
# Olá, Fulano de Tal
# A sua fatura com vencimento em 9 de Janeiro no valor de R$ 350,00 está fechada.
# ==========================================================

nome_do_cliente = input("Digite o nome do cliente: ")
dia_de_vencimento = input("Digite o dia de vencimento: ")
mês_de_vencimento = input("Digite o mês de vencimento: ")
valor_da_fatura = input("Digite o valor da fatura: ")

print(f"Olá, {nome_do_cliente}\nA sua fatura com vencimento em {dia_de_vencimento} de {mês_de_vencimento} no valor de R$ {valor_da_fatura} está fechada.")