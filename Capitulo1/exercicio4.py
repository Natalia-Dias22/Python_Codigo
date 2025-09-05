distancia = float(input("Qual a distância da sua viagem em km: "))

if distancia <= 200:
    preco = float(distancia * 0.5)

else:
    preco = float(distancia * 0.45)

print("O valor da sua viagem deu: ", preco)