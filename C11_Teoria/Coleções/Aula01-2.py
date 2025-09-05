lista = ["Goku", "Vegeta", "Trunks", 'Gohan']
print(lista)
#INSERINDO ELEMENTOS
lista.append("Bulma")
lista.insert(1, "kuririn")
print(lista)
lista[0] = 'Piccolo'


#EXCLUINDO ELEMENTOS
del lista[0]#Remoção pelo indice
lista.remove('Bulma ') #Remoção pelo valor