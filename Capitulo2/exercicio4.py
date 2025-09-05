pessoas = []

for i in range(3):
    nome = input(f"Digite o nome da pessoa {i+1}: ")
    peso = float(input(f"Digite o peso da pessoa {i+1}: "))
    pessoas.append((nome, peso))

#Guardo o nome
maior_peso = pessoas[0]
menor_peso = pessoas[0]

for pessoa in pessoas[1:]:
    if pessoa[1] > maior_peso[1]:
        maior_peso = pessoa
    if pessoa[1] < menor_peso[1]:
        menor_peso = pessoa

print(f"Maior peso: {maior_peso[0]} com {maior_peso[1]} kg")
print(f"Menor peso: {menor_peso[0]} com {menor_peso[1]} kg")
