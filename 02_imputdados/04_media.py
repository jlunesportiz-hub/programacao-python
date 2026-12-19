aluno=input("Nome do aluno")

nota1=float(input("Primeira nota: "))
nota2=float(input("Seguna nota:"))
nota3=float(input("Terceira nota: "))

media=(nota1 +nota2 +nota3) / 3

print("=" * 40)
print("BOLETIM ESCOLAR")
print("=" * 40)

print(f"Aluno: {aluno}")
print(f"nota1: {nota1:.2f}")
print(f"Nota2: {nota2:.2f}")
print(F"Nota3: {nota3:.2F}")
print(f"Média: {media:2f}")