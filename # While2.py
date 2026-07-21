opcao = "sf"
senha = "Python123"
cont=1
while opcao != senha:
    print ("Digite sua senha ?")
    opcao = input("Senha : ")
    if opcao == senha: print("Bem vindo ao sistema")
    elif cont >  3 : break
    cont += 1
