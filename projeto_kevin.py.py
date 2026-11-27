# AV1 Prática - Agenda de Contatos
# Estrutura de dados: lista de dicionários (4 chaves por contato)
# Identificador único: telefone

contatos = [
    {"nome": "Ellen gomes", "telefone": "11999990000", "email": "ellen@email.com", "categoria": "Amigos"},
    {"nome": "Maria Silva", "telefone": "11988881111", "email": "maria@email.com", "categoria": "Família"},
    {"nome": "Claudinho alves", "telefone": "11977772222", "email": "claudinho@email.com", "categoria": "Trabalho"},
]


def exibir_menu():
    # Só mostra as opções na tela
    print("\n=== AGENDA DE CONTATOS ===")
    print("1 - Cadastrar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Remover contato")
    print("5 - Sair")


def listar(lista):
    # Trata lista vazia
    if len(lista) == 0:
        print("\nNenhum contato cadastrado.")
        return

    print("\n--- LISTA DE CONTATOS ---")
    for i in range(len(lista)):
        print(f"{i + 1}. {lista[i]['nome']}")
        print(f"   Telefone : {lista[i]['telefone']}")
        print(f"   E-mail   : {lista[i]['email']}")
        print(f"   Categoria: {lista[i]['categoria']}")
        print("   " + "-" * 25)


def cadastrar(lista):
    print("\n--- CADASTRAR CONTATO ---")

    # strip() tira espaços no começo e no fim
    nome = input("Nome: ").strip()
    telefone = input("Telefone (só números): ").strip()
    email = input("E-mail: ").strip()
    categoria = input("Categoria (Amigos, Família, Trabalho...): ").strip()

    # Validação 1: nenhum campo pode ficar vazio
    if nome == "" or telefone == "" or email == "" or categoria == "":
        print("Erro: todos os campos são obrigatórios. Contato não cadastrado.")
        return

    # Validação 2: telefone só com dígitos
    if not telefone.isdigit():
        print("Erro: o telefone deve conter apenas números. Contato não cadastrado.")
        return

    # Validação 3: identificador único (telefone não pode repetir)
    for contato in lista:
        if contato["telefone"] == telefone:
            print("Erro: já existe um contato com esse telefone.")
            return

    # Monta o dicionário e adiciona no final da lista
    novo = {"nome": nome, "telefone": telefone, "email": email, "categoria": categoria}
    lista.append(novo)
    print(f"Contato '{nome}' cadastrado com sucesso!")


def busca_sequencial(lista, termo):
    # Busca sequencial com flag.
    # Compara o termo com o telefone OU com o nome (sem diferenciar maiúsculas).
    # Retorna (indice, comparacoes). Se não achar, o índice é -1.
    termo = termo.lower()
    encontrado = False        # flag: vira True quando achar
    indice = -1
    comparacoes = 0

    for i in range(len(lista)):
        comparacoes += 1
        if lista[i]["telefone"] == termo or lista[i]["nome"].lower() == termo:
            encontrado = True
            indice = i
            break             # para de procurar assim que achar

    if not encontrado:
        indice = -1
    return indice, comparacoes


def buscar(lista):
    print("\n--- BUSCAR CONTATO ---")

    if len(lista) == 0:
        print("A agenda está vazia, não há o que buscar.")
        return

    termo = input("Digite o nome completo ou o telefone: ").strip()
    if termo == "":
        print("Erro: digite algo para buscar.")
        return

    indice, comparacoes = busca_sequencial(lista, termo)

    if indice == -1:
        print("Contato NÃO encontrado.")
    else:
        print("Contato encontrado!")
        print(f"   Nome     : {lista[indice]['nome']}")
        print(f"   Telefone : {lista[indice]['telefone']}")
        print(f"   E-mail   : {lista[indice]['email']}")
        print(f"   Categoria: {lista[indice]['categoria']}")
    print(f"(Comparações feitas: {comparacoes})")


def remover(lista):
    print("\n--- REMOVER CONTATO ---")

    if len(lista) == 0:
        print("A agenda está vazia, não há o que remover.")
        return

    termo = input("Digite o nome completo ou o telefone do contato: ").strip()
    if termo == "":
        print("Erro: digite algo para remover.")
        return

    indice, _ = busca_sequencial(lista, termo)

    if indice == -1:
        print("Contato NÃO encontrado. Nada foi removido.")
    else:
        # pop(indice) remove pela posição e devolve o item removido
        removido = lista.pop(indice)
        print(f"Contato '{removido['nome']}' removido com sucesso!")


# Programa principal: o menu repete até o usuário escolher 5
opcao = ""
while opcao != "5":
    exibir_menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar(contatos)
    elif opcao == "2":
        listar(contatos)
    elif opcao == "3":
        buscar(contatos)
    elif opcao == "4":
        remover(contatos)
    elif opcao == "5":
        print("Saindo... Até logo!")
    else:
        print("Opção inválida! Digite um número de 1 a 5.")