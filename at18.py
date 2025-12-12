op = 0
while op != 3:
    print("\n1 - Somar")
    print("2 - Subtrair")
    print("3 - Sair")
    op = int(input("Escolha: "))
    if op == 1:
        a = int(input("A: "))
        b = int(input("B: "))
        print("Soma =", a + b)
    elif op == 2:
        a = int(input("A: "))
        b = int(input("B: "))
        print("Subtração =", a - b)
print("Encerrado.")