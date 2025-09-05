conjunto1 = {"Iphone", "Samsung", "Xiaomi"}
conjunto2 = {"Motorola", "Nokia", "Samsung"}

# Modelos no total (união)
modelos_totais = conjunto1.union(conjunto2)
print("Modelos disponíveis no total:", modelos_totais)

# Modelos presentes em ambas as lojas (interseção)
modelos_ambos = conjunto1.intersection(conjunto2)
print("Modelos disponíveis em ambas as lojas:", modelos_ambos)