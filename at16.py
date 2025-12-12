positivos = 0
for i in range(1, 11):
    num = int(input(f"Digite o {i}º número: "))
    if num > 0:
        positivos += 1
print("Quantidade de números positivos:", positivos)