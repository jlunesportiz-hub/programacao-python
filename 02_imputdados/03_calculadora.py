numero1=int(input("Primeiro nùmero inteiro:"))
numero2=int(input("Segundo número inteiro diferente de zero:"))

soma=numero1 + numero2
subtracao=numero1 - numero2
multiplicacao=numero1 * numero2
divisao=numero1 / numero2
quociente=numero1 // numero2
resto=numero1 % numero2
potencia=numero1 ** numero2
print("=" *40)
print("CALCULADORA ARITMÉTICA")
print("=" *40)

print(f"Soma: {soma}")
print(f"subtracao: {subtracao}")
print(f"multiplicacao: {multiplicacao}")
print(f"divisao: {divisao}")
print(f"divisao pelo piso:{quociente}")
print(f"resto: {resto}")
print(f'potencia: {potencia}')