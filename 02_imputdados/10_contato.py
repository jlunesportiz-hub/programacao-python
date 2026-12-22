TITULO= "SISTEMA DE GERENCIAMENTO DE CONTATOS"
linha="=" * 45
print(f"{linha}\n{TITULO}\n{linha}")

codigo=int(input("Código: "))
nome=input("Nome: ").strip ()
idade=int(input("Idade: "))

telefone=input("Telefone: ").strip()
email=input("Email: ").strip()
cidade=input("Cidade: ").strip()
categoria=input("Categoria: ").strip()

print(f"\n(linha)\nFICHA DO CONTATO\n(linha)")

print(f"Código: {codigo}")
print(f"Nome {nome}")
print(f"Idade:{idade}anos")
print(f"Telefone: {telefone}")
print(f"Email: {email}")
print(f"Cidade: {cidade}")
print(f"Categoria: {categoria}")

print(linha)
print("Ficha recebida com sucesso!")