## Aluno
- JOÃO RYAN OLIVIERA DO NASCIMENTO
- 20251111501


## Motivo da escolha 

 - Foi um dos projetos mais desafiadores que fiz em sala de aula usando python, não sou acostumado com a liguagem usada, mas consegui misturar a experiência 
   com Javascript e entregar da malhor forma.

# Sistema de Conta Bancária em Python

Este projeto é uma simulação simples de um sistema bancário executado via terminal. Ele permite ao usuário realizar operações básicas de gerenciamento de conta, como visualizar saldo, depositar, sacar e consultar o extrato das transações.

## Arquitetura e Organização: Por que dois arquivos?

O projeto foi intencionalmente dividido em dois arquivos distintos: um para as funções a nível de interface/comando (`BankCount.py`) e outro para o fluxo principal de execução (`main.py`). 

A decisão de separar o código foi tomada visando a legibilidade e a organização da lógica. Como sou acostumado com ecossistemas como TypeScript e Node.js, essa é uma prática padrão (conhecida como "Separação de Responsabilidades"). 

Assim como no Node.js nós separamos os Controllers e Services do arquivo principal de Rotas (ou do servidor em si), no Python utilizamos os módulos (o comando `import`) para isolar a lógica. Essa abordagem traz benefícios diretos:
- O arquivo principal (`main.py`) fica limpo e focado apenas no controle de fluxo (o laço de repetição e as condicionais).
- As regras de negócio (`BankCount.py`) ficam isoladas em seu próprio ambiente, facilitando a manutenção.
- O código se torna modular, permitindo que as funções sejam importadas e reutilizadas em outras partes de um sistema maior no futuro, sem duplicar código.

---

## Estrutura do Código e Explicação

### 1. Módulo de Funções (`BankCount.py`)

Este arquivo funciona como um serviço que guarda as regras e comportamentos do sistema bancário.

```python
# BankCount.py

def exibir_menu():
    print("\n SUA CONTA BANCÁRIA")
    print("1: Consultar Saldo")
    print("2: Depositar")
    print("3: Sacar")
    print("4: Extrato")
    print("5: Sair")
    return input("Escolha uma opção: ")

def realizar_deposito(saldo_atual, historico):
    valor = float(input("Deposite seu primeiro saldo: "))
    if valor > 0:
        saldo_atual += valor      
        historico.append(f"Depósito: R$ {valor:.2f}")
        print("Depósito realizado!")
    else:
        print("Valor inválido.")
    return saldo_atual


