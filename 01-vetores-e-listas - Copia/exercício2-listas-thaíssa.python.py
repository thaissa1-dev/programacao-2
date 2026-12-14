numeros = []


numeros.append(10)      
numeros.append(20)       
numeros.insert(1, 15)    
numeros.append(30)      
numeros.insert(0, 5)    

print(f"Lista inicial criada: {numeros}\n")

valor_busca = int(input("Digite um número para buscar na lista: "))

if valor_busca in numeros:
    indice = numeros.index(valor_busca)
    print(f"O número {valor_busca} foi encontrado no índice {indice}.\n")
else:
    print(f"O número {valor_busca} não existe na lista.\n")


valor_excluir = int(input("Digite um número da lista que você deseja excluir: "))

if valor_excluir in numeros: 
    indice_excluir = numeros.index(valor_excluir)
    print(f"O valor {valor_excluir} está na posição (índice) {indice_excluir}.")

    valor_removido = numeros.pop(indice_excluir)
    print(f"Valor excluído : {valor_removido}")
    print(f"Lista final: {numeros}")
else:
    print("Esse número não está na lista e não pode ser excluído.")
