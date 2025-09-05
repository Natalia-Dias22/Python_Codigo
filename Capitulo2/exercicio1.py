lista = ["Barcelona", "Real Madrid", "Atlético de Madrid", "Athletic de Bilbao", "Villarreal"]
print(lista)

# Exercício 1a
print("3 primeiros colocados:", lista[:3])

# Exercício 1b
print("2 últimos colocados:", lista[-2:])

# Exercício 1d
posicao = lista.index("Barcelona")
print("Posição do Barcelona na ordem alfabética:", posicao)

# Exercício 1c
lista.sort()
print("Ordem alfabética:", lista)
