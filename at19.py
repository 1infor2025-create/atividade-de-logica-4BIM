a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
print(f"Números ímpares entre {a} e {b}:")
for i in range(a + 1, b):
    if i % 2 != 0:
        print(i)