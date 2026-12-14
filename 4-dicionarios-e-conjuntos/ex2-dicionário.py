def mostrar_menu():
    print()
    print("========== MENU ==========")
    print("1 | Cadastrar um aluno")
    print("2 | Consultar um aluno")
    print("3 | Atualizar o cadastro de um aluno")
    print("4 | Excluir um aluno")
    print("5 | Listar alunos")
    print("0 | Sair")
    print("==========================")

def buscar(lista, matricula):
    for i in range(len(lista)):
        if lista[i]["matricula"] == matricula:
            return i
    return -1

def deseja_voltar():
    while True:
        print()
        print("1 | Voltar ao menu   0 | Sair do programa")
        r = input("Digite a opção: ")
        if r == "1":
            return True
        elif r == "0":
            return False
        else:
            print("[ERRO] Opção inválida.")

def cadastrar(lista):
    matricula = input("Digite a matrícula do aluno: ")
    posicao = buscar(lista, matricula)
    
    if posicao != -1:
        print(f"[ERRO] A matrícula {matricula} já está cadastrada.")
    else:
        nome = input("Digite o nome do aluno: ")
        idade = int(input("Digite a idade do aluno: "))
        curso = input("Digite o curso (sigla): ")
        modulo = int(input("Digite o módulo (1 a 8): "))
        materia = input("Digite a matéria preferida: ")
        
        aluno = {
            "matricula": matricula,
            "nome": nome,
            "idade": idade,
            "curso": curso,
            "modulo": modulo,
            "materia": materia
        }
        lista.append(aluno)
        print(f"[OK] O aluno {nome} foi cadastrado.")
    print("Lista atual:", lista)


def consultar(lista):
    matricula = input("Digite a matrícula do aluno para consultar: ")
    posicao = buscar(lista, matricula)
    if posicao != -1:
        aluno = lista[posicao]
        print(f"[OK] Aluno encontrado na posição {posicao}:")
        print(f"     Nome: {aluno['nome']} | Idade: {aluno['idade']} | Curso: {aluno['curso']} | Módulo: {aluno['modulo']} | Matéria: {aluno['materia']}")
    else:
        print(f"[AVISO] A matrícula {matricula} não está na lista.")
    print("Lista atual:", lista)


def atualizar(lista):
    matricula = input("Digite a matrícula do aluno que será atualizado: ")
    posicao = buscar(lista, matricula)
    if posicao != -1:
        aluno = lista[posicao]
        antigo_nome = aluno["nome"]
        print(f"Atualizando dados do aluno {antigo_nome}:")
        aluno["nome"] = input("Digite o novo nome: ")
        aluno["idade"] = int(input("Digite a nova idade: "))
        aluno["curso"] = input("Digite o novo curso (sigla): ")
        aluno["modulo"] = int(input("Digite o novo módulo (1 a 8): "))
        aluno["materia"] = input("Digite a nova matéria preferida: ")
        print(f"[OK] Os dados do aluno {antigo_nome} foram atualizados.")
    else:
        print(f"[AVISO] A matrícula {matricula} não está na lista.")
    print("Lista atual:", lista)

def excluir(lista):
    print("Excluir por: 1 | Matrícula   2 | Posição")
    r = input("Digite a opção: ")
    if r == "1":
        matricula = input("Digite a matrícula do aluno para excluir: ")
        posicao = buscar(lista, matricula)
        if posicao != -1:
            aluno_para_remover = lista[posicao]
            lista.remove(aluno_para_remover)
            print(f"[OK] O aluno {aluno_para_remover['nome']} foi excluído.")
        else:
            print(f"[AVISO] A matrícula {matricula} não está na lista.")
    elif r == "2":
        pos = int(input("Digite a posição para excluir: "))
        if 0 <= pos < len(lista):
            excluido = lista.pop(pos)
            print(f"[OK] O aluno {excluido['nome']} da posição {pos} foi excluído.")
        else:
            print(f"[AVISO] A posição {pos} não existe na lista.")
    else:
        print("[ERRO] Opção inválida.")
    print("Lista atual:", lista)

def listar(lista):
    if len(lista) == 0:
        print("[AVISO] A lista de alunos está vazia.")
    else:
        print("--- LISTA DE ALUNOS ---")
        for aluno in lista:
            print(f"Matrícula: {aluno['matricula']}, Nome: {aluno['nome']}, Idade: {aluno['idade']}, Curso: {aluno['curso']}, Módulo: {aluno['modulo']}, Matéria: {aluno['materia']}")

def main():
    lista_alunos = []

    while True:
        mostrar_menu()
        op = input("Digite a opção: ")

        if op == "1":
            cadastrar(lista_alunos)
        elif op == "2":
            consultar(lista_alunos)
        elif op == "3":
            atualizar(lista_alunos)
        elif op == "4":
            excluir(lista_alunos)
        elif op == "5":
            listar(lista_alunos)
        elif op == "0":
            break
        else:
            print("[ERRO] Opção inválida. Escolha uma opção do menu.")
            continue

        if not deseja_voltar():
            break

    print("Encerrando o programa!")

main()