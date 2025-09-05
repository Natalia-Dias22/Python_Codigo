x = int(input("Escolha o número que deseja multiplicar: "))
intervalor1 = int(input("Escolha o primeiro valor do intervalo: "))
intervalor2 = int(input("Escolha o segundo valor do intervalo: "))

for c in range(intervalor1,intervalor2+1):
    print(f"{x} x {c} = {x * c}")
