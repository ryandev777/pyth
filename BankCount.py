def exibir_menu():
    print("\n--- SISTEMA BANCÁRIO ---")
    print("1. Consultar Saldo")
    print("2. Depositar")
    print("3. Sacar")
    print("4. Extrato")
    print("5. Sair")
    return input("Escolha uma opção: ")

def realizar_deposito(saldo_atual, historico):
    valor = float(input("Digite o valor do depósito: "))
    if valor > 0:
        saldo_atual += valor
        historico.append(f"Depósito: R$ {valor:.2f}")
        print("Depósito realizado!")
    else:
        print("Valor inválido.")
    return saldo_atual