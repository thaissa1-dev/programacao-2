numeros=[]

num_lido = int(input("Número:"))
numeros.append(num_lido)
num_lido = int(input("Número"))
numeros.append(num_lido)
num_lido = int(input("Número"))
numeros.append(num_lido)
num_lido = int(input("Número"))
numeros.append(num_lido)
num_lido = int(input("Número"))
numeros.append(num_lido)

while True:
    print("1 Inserir")
    print("2 Buscar")
    print("3 Excluir")
    print("0 Sair")
    op = input("Opção:")
    
    if op == "1":
        print(numeros)
        num_lido = int(input("Número:"))
        numeros.append(num_lido)
        print(numeros)
        
    elif op == "2":
    num_lido = int(input("Número para verificar se está na lista:"))
    if num_lido in numeros:
        print("Está no indice(posição):", numeros.index(num_lido))
    else:
        print(Não encontrado na lista de números)
        
    elif op == "3":
    num_lido = int(input("Número para excluir da lista:"))
    numeros.remove(num_lido)
    print(numeros)
   
    elif op =="4":
    print(numeros)
    elif op == "0":
        break
    else:
        print("Opção inválida")
        