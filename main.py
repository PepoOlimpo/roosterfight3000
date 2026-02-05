import json
import os

ARQUIVO = "rooster.json"


#As funções p carregar e salvar dados em arquivo json

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)




def listar(lista):
    if not lista:
        print("\nNenhuma espécie cadastrada.\n")
        return

    print("\n=== ESPÉCIES DE GALOS ===")
    for galo in lista:
        print(f"""
ID: {galo['id']}
Nome: {galo['nome']}
Cor: {galo['cor']}
Peso Médio: {galo['peso']}
Origem: {galo['origem']}
Descrição: {galo['descricao']}
--------------------------""")


def criar(lista):
    print("\n=== NOVA ESPÉCIE ===")

    nome = input("Nome da espécie: ").strip()
    if not nome:
        print("Nome é obrigatório!")
        return

    cor = input("Cor predominante: ")
    peso = input("Peso médio: ")
    origem = input("Origem/País: ")
    descricao = input("Descrição: ")

    novo_id = len(lista) + 1

    galo = {
        "id": novo_id,
        "nome": nome,
        "cor": cor,
        "peso": peso,
        "origem": origem,
        "descricao": descricao
    }

    lista.append(galo)
    salvar(lista)
    print("Espécie cadastrada com sucesso!\n")


def ler(lista, id_busca):
    for galo in lista:
        if galo["id"] == id_busca:
            print("\nEspécie encontrada:")
            print(galo)
            return
    print("ID não encontrado.\n")


def atualizar(lista, id_busca):
    for galo in lista:
        if galo["id"] == id_busca:
            print("\n=== ATUALIZAR ===")

            galo["nome"] = input(f"Nome ({galo['nome']}): ") or galo["nome"]
            galo["cor"] = input(f"Cor ({galo['cor']}): ") or galo["cor"]
            galo["peso"] = input(f"Peso ({galo['peso']}): ") or galo["peso"]
            galo["origem"] = input(f"Origem ({galo['origem']}): ") or galo["origem"]
            galo["descricao"] = input(f"Descrição ({galo['descricao']}): ") or galo["descricao"]

            salvar(lista)
            print("Atualizado com sucesso!\n")
            return

    print("ID não encontrado.\n")


def deletar(lista, id_busca):
    for galo in lista:
        if galo["id"] == id_busca:
            lista.remove(galo)
            salvar(lista)
            print("Removido com sucesso!\n")
            return

    print("ID não encontrado.\n")


#funções do menu

def menu():
    lista = carregar()

    while True:
        print("""
1 - Listar
2 - Criar
3 - Ler por ID
4 - Atualizar
5 - Deletar
0 - Sair
""")

        opcao = input("Escolha: ")

        if opcao == "1":
            listar(lista)

        elif opcao == "2":
            criar(lista)

        elif opcao == "3":
            try:
                id_busca = int(input("ID: "))
                ler(lista, id_busca)
            except:
                print("ID inválido!\n")

        elif opcao == "4":
            try:
                id_busca = int(input("ID: "))
                atualizar(lista, id_busca)
            except:
                print("ID inválido!\n")

        elif opcao == "5":
            try:
                id_busca = int(input("ID: "))
                deletar(lista, id_busca)
            except:
                print("ID inválido!\n")

        elif opcao == "0":
            salvar(lista)
            print("Saindo...")
            break

        else:
            print("Opção inválida!\n")


menu()
