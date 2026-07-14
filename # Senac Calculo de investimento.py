# Senac Calculo de investimento 
# # Informe INVESTIMENTO

#Informe o juros simples e valor total da plicação 
if __name__ == "__main__":
    capital = float(input("informe o capital desejado?"))
    taxa = float(input("informe a taxa ?"))
    meses = int(input("informe a quantidade de meses ?"))
    valor = (capital + (capital* taxa * meses))

    print(f"Calculo de juros simples:{valor:.4f}")
    print("alterei")
    print("#" * 20)