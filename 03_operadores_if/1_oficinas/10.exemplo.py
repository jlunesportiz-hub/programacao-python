saldo = 1500
saque=float(input("Valor para saque").replace(".",","))
saldoatual =saldo -saque

if saque<=saldo:
    print(f"Saque de R$ {saque:.2f}")
    print(f"Realizado com sucesso!")
    print(F"Saldo atual R$ {saldo -saque}")
else:
    print(f"Saque de R$ {saque:.2F}] não autorizado)".replace(".",","))
    print(f" Saldo atual: R$ {saldo:.2F}")
    print(f"Saldo insuficiente")