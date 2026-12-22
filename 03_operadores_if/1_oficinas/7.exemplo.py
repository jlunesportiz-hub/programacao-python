media = 8
frequencia = 80
# monte o algoritmo para retornat True ou False
# se aluno aprovado ou média acima de 7
# e frequencia acima ou igual a 75
# use input para informar a média e a frequencia


media= float(input("digite a média"))
frequencia=float(input("digite a frequencia"))
teste =media>=7 and frequencia >=75

print(f"Média do aluno: {media}")
print(f"Frequeencia do aluno: {frequencia}")
print(f"A média e a frequencia aprovam o aluno")
print(f"Aluno aprovado por média e frequencia {teste}")