maior = None
menor = None
for i in range(1, 11):
    num = int(input(f"Digite o {i}º número: "))
    if maior is None or num > maior:
        maior = num
    if menor is None or num < menor:
        menor = num
print("Maior número:", maior)
print("Menor número:", menor)