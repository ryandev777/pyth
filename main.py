
from BankCount import exibir_menu, realizar_deposito


saldo = float(input("Informe o saldo inicial: "))
transacoes = [f"Saldo Inicial: R$ {saldo:.2f}"]


while True:
    opcao = exibir_menu()

    if opcao == "1":
        print(f"Saldo: R$ {saldo:.2f}")
    
    elif opcao == "2":
        saldo = realizar_deposito(saldo, transacoes)
    
    elif opcao == "3":
        valor_saque = float(input("Valor do saque: "))
        
       
        if 0 < valor_saque <= saldo:
            saldo -= valor_saque  
            transacoes.append(f"Saque: R$ {valor_saque:.2f}")  
            print("Saque realizado!")
        else:
            print("Saldo insuficiente ou valor inválido.")
            
    elif opcao == "4":
       
        for t in transacoes:
            print(t)
            
    elif opcao == "5":
        print("Adeus Humano Patético")
        break 