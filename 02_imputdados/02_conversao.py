produto=input("Produto: ").strip()
quantidade=int(input("quantidade: "))
preco=float(input("preço: ").replace(",","."))

print("="*40)
print("CADASTRO DE PRODUTO")
print("="*40)
print(type(produto))
print(type(quantidade))
print(type(preco))

print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço: R$ {preco:.2f}")

print("\nTIPOS DE DADOS")
print(type(produto))
print(type(quantidade))
print(type(preco))