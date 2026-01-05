# Sejam n o número de peças inicial e m o número máximo de peças que é possível retirar em uma rodada.

def  computador_escolhe_jogada(n,m):
    
def  usuario_escolhe_jogada(n,m):
    
def partida():
    n = int(input("Quantas peças? "))
    m = int(input("Limite de peças por jogada? "))
    
    if n % (m + 1) == 0:
        print("Você começa!")
        usuario_escolhe_jogada(n,m)
        
    else:
        print("Computador começa!")
        computador_escolhe_jogada(n,m)
        


def campeonato():
    
        
print("Bem-vindo ao jogo do NIM! Escolha: ")

escolha = int(input("1 - para jogar uma partida isolada \n 2 - para jogar um campeonato"))

if escolha == 1:
    print("Voce escolheu uma partida isolada")
    partida()
else:
    print("Voce escolheu um campeonato!")
    campeonato()