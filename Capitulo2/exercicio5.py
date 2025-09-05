n = int(input("Quantas pessoas você vai cadastrar? "))

soma_idade = 0
contador_mulheres_menos_20 = 0

for i in range(n):
    print(f"--- Pessoa {i+1} ---")
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    sexo = input("Sexo (M/F): ").strip().upper()

    soma_idade += idade

    # conta quantas mulheres têm menos de 20 anos
    if sexo == "F" and idade < 20:
        contador_mulheres_menos_20 += 1

media_idade = soma_idade / n

print("Média de idade do grupo: ", media_idade)
print("Quantidade de mulheres com menos de 20 anos: ", contador_mulheres_menos_20)
