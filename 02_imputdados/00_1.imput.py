nome=input("Digite um nome: ")
print("boas Vindas")
print(f"boas Vindas {nome}")
valor=float(input("Digite um valor:"))
quantidade=int(input("Digite uma quantidade"))

total=valor * quantidade
print(f"valor digitado: {valor}")
print(f"quantidade: {quantidade}")
print(f"saldo total: {total}")

valor=float(input(f"{nome}digite um valor:"))
quantidade=int(input(f"{nome}digite uma quantidade:"))
total=valor * quantidade
print(f"valor digitado: r${valor:.2f}".replace(".",","))
print(f"quantidade: {quantidade}")
print(f"saldo total: {total:.2f}".replace(".",","))