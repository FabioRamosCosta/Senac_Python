import sys

#Informe o se é pedra, tesoura ou papel
if __name__ == "__main__":
    jogando = 1 
while jogando == 1:
    nome = input("Jogador 1 - informe se é Papel, Tesoura ou Pedra ?")
    nome2 = input("Jogador 2 - informe se é Papel, Tesoura ou Pedra ?")
    if nome==nome2:
        print("Empate!")
        break # Sai do loop e vai para a linha logo abaixo dele
    if nome=="Pedra":
        if nome2=="Tesoura":
            print("Jogador 1 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
        elif nome2=="Papel":
            print("Jogador 2 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
    elif nome=="Tesoura":
        if nome2 =="Papel":
            print("Jogador 1 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
        elif nome2=="Pedra":
            print("Jogador 2 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
    elif nome=="Papel":
        if nome2 =="Pedra":
            print("Jogador 1 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
        elif nome2=="Tesoura":
            print("Jogador 2 ganhou")
            jogando=2
            jogando = int(input("Se Desejar continuar jogando digite 1 se não digite qual numero diferente de 1?"))
    



                