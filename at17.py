soma = 0
quant = 0
while True:
    idade = int(input("Digite uma idade (0 para parar): "))
    if idade == 0:
        break
    soma += idade
    quant += 1
if quant > 0:
    media = soma / quant
    print("A média das idades é:", media)
else:
    print("Nenhuma idade foi informada.")