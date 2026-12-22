media= float(input("Digite a média"))
# >=5 recuperação
# >= 7 aprovado
# reprovado
# ------------5--------7--------
#    reprovou    recup    aprov
# se usar maior venha da direita para a esquerda
# se usar menor venha da esuqerda para a direita
print(f"Média do aluno: {media:.2f}")
print("Resultado da avaliação")
if media>=7:
    print("Aprovado")
elif media>=5:
    print("Recuperação")
else:
    print("Reprovado")