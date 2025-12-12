quant = soma = pares = 0
maior = menor = None
while True:
    num = int(input("Digite um número (0 para parar): "))
    if num == 0:
        break
    soma += num
    quant += 1
    if num % 2 == 0:
        pares += 1
    if maior is None or num > maior:
        maior = num
    if menor is None or num < menor:
        menor = num
if quant > 0:
    media = soma / quant
    print(f"\nQuantidade de números digitados: {quant}")
    print(f"Média dos números: {media}")
    print(f"Maior número: {maior}")
    print(f"Menor número: {menor}")
    print(f"Quantidade de números pares: {pares}")
else:
    print("Nenhum número foi digitado.")