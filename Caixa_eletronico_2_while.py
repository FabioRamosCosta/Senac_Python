SALDO = 1000
extrato = []
totalmovimentado = 0 
while True:
    print("1 - Saque: ")
    print("2 - Deposito: ")
    print("3 - Consultar saldo: ")
    print("4 - Transferencia de valor: ")
    print("5 - Extrato : ")
    print("6 - Sair: ")
    opcao = input("Escolha uma opção: ")
    match  opcao:
        case "1":
              valor = float(input("Valor do saque: R$"))
              if valor <= 0:
                   print("Valor inválido. ")
              elif valor > SALDO:
                print("Valor maior que o saldo:")
              else:
                   SALDO = SALDO - valor
                   extrato.append(f" Saque realizado no valor de {valor} com novo saldo: {SALDO}")
                   print(f"Saque realizado, saldo = {SALDO}")
        case "2":
                   valor = float(input("Valor do deposito: R$ "))
                   if valor > 0:
                       SALDO = SALDO + valor
                       extrato.append(f" Deposito realizado no valor de {valor} com novo saldo: {SALDO}")
                       print(f"Deposito realizado - saldo atualizado R$ {SALDO}")
        case "3":
              print(f"Saldo disponivel R$ {SALDO}")

        case "4":
              nome_favorecido = input("Favor informar o nome do favorecido: ")
              valor = float(input("Valor a ser tranferido : R$"))
              if valor <= 0:
                   print("Valor inválido. ")
              elif valor > SALDO:
                print("Valor maior que o saldo:")
              else:
                   SALDO = SALDO - valor
                   extrato.append(f" Transferencia realizada no valor de {valor} com novo saldo: {SALDO}")
                   print(f"Saque realizado, saldo = {SALDO}")
        case "5":
              print("Extrato :")
              if len(extrato)==0:
                   print("Nenhuma movimentação")
              else:
                   for i in extrato:
                        print(i) 
        case "6":
              print("Programa encerrado")
              print(f"Seu saldo final é : {SALDO}")
              termo_procurado = "Deposito"
              termo_procurado_saques = "Saque"
              termo_procurado_transferencia = "Transferencia"
              # Cria uma nova lista com a contagem para cada linha
              contagens = [linha.count(termo_procurado) for linha in extrato]
              contagens_saques = [linha.count(termo_procurado_saques) for linha in extrato]
              contagens_transferencias = [linha.count(termo_procurado_transferencia) for linha in extrato]
              print(contagens)
              quantidade_depositos = contagens.count(1)
              quantidade_saques = contagens_saques.count(1)
              quantidade_transferencias = contagens_transferencias.count(1)

              if quantidade_depositos > 0 : 
                   print(f"O numero total de deposito(s) foi(ram) de : {quantidade_depositos}")
              else:
                   print("Não foi identificado depositos")
            
              if quantidade_saques > 0 : 
                   print(f"O numero total de saques(s) foi(ram) de : {quantidade_saques}")
              else:
                   print("Não foi identificado saques")
            
              if quantidade_transferencias > 0 : 
                   print(f"O numero total de transferencias(s) foi(ram) de : {quantidade_transferencias}")
              else:
                   print("Não foi identificado transferencias")
              break
        case _:
                print("Opção invalida")