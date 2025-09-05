import random

numero = random.randint(1000, 9999)

print("Numero sorteado foi :", numero)

unidade = (numero % 10) * 1
dezena = ((numero // 10) % 10) * 10
centena = ((numero // 100) % 10) * 100
milhar = (numero // 1000) * 1000

print("Milhar:", milhar)
print("Centena:", centena)
print("Dezena:", dezena)
print("Unidade:", unidade)

