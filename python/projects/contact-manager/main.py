
lista_contatos = []

FAVORITO = True
NAO_FAVORITO = False


def listar_nomes_contatos():
    if not lista_contatos:
        print("\nSua agenda está vazia!")
        return False

    for i, contato in enumerate(lista_contatos):
        print(f"{i} - {contato['nome']}")

    return True


def adicionar_contato():
    print("\n--- Adicionar contato ---")

    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    if not nome or not telefone or not email:
        print("Todos os campos são obrigatórios!")
        return

    resposta = input("Deseja favoritar? (s/n): ").strip().lower()

    favorito = FAVORITO if resposta == "s" else NAO_FAVORITO

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }

    lista_contatos.append(contato)

    print("\nContato adicionado com sucesso!")


def editar_contato():
    print("\n--- Editar contato ---")

    if not listar_nomes_contatos():
        return

    try:
        indice = int(input("\nDigite o número do contato: "))

        if indice < 0 or indice >= len(lista_contatos):
            print("Contato não encontrado!")
            return

        contato = lista_contatos[indice]

        print("""
        O que deseja alterar?
        1 - Nome
        2 - Telefone
        3 - E-mail
        4 - Favorito
        """)

        decisao = int(input("Escolha: "))

        if decisao == 1:
            novo_valor = input("Novo nome: ").strip()
            if novo_valor:
                contato["nome"] = novo_valor

        elif decisao == 2:
            novo_valor = input("Novo telefone: ").strip()
            if novo_valor:
                contato["telefone"] = novo_valor

        elif decisao == 3:
            novo_valor = input("Novo e-mail: ").strip()
            if novo_valor:
                contato["email"] = novo_valor

        elif decisao == 4:
            resposta = input("Favorito? (s/n): ").strip().lower()

            if resposta in ("s", "n"):
                contato["favorito"] = resposta == "s"
            else:
                print("Resposta inválida!")
                return

        else:
            print("Opção não reconhecida!")
            return

        print("\nContato atualizado com sucesso!")

    except ValueError:
        print("Digite um número válido!")


def deletar_contato():
    print("\n--- Deletar contato ---")

    if not listar_nomes_contatos():
        return

    try:
        indice = int(input("\nDigite o número do contato: "))

        if indice < 0 or indice >= len(lista_contatos):
            print("Contato não encontrado!")
            return

        contato_removido = lista_contatos.pop(indice)

        print(
            f"\nO contato {contato_removido['nome']} "
            "foi removido com sucesso!"
        )

    except ValueError:
        print("Digite um número válido!")


def favoritar_contato():
    print("\n--- Favoritar contato ---")

    if not listar_nomes_contatos():
        return

    try:
        indice = int(input("\nDigite o número do contato: "))

        if indice < 0 or indice >= len(lista_contatos):
            print("Contato não encontrado!")
            return

        contato = lista_contatos[indice]

        if contato["favorito"]:
            resposta = input(
                "Este contato já é favorito. Deseja remover? (s/n): "
            ).strip().lower()

            if resposta == "s":
                contato["favorito"] = NAO_FAVORITO
                print("Contato removido dos favoritos!")

        else:
            resposta = input(
                "Deseja adicionar aos favoritos? (s/n): "
            ).strip().lower()

            if resposta == "s":
                contato["favorito"] = FAVORITO
                print("Contato adicionado aos favoritos!")

    except ValueError:
        print("Digite um número válido!")


def listar_contatos():
    print("\n--- Lista de contatos ---")

    if not lista_contatos:
        print("Sua agenda está vazia!")
        return

    for contato in lista_contatos:
        status = "Sim" if contato["favorito"] else "Não"

        print(f"""
Nome: {contato['nome']}
Telefone: {contato['telefone']}
E-mail: {contato['email']}
Favorito: {status}
------------------------------
""")


def listar_favoritos():
    print("\n--- Contatos favoritos ---")

    favoritos = [
        contato for contato in lista_contatos
        if contato["favorito"]
    ]

    if not favoritos:
        print("Você ainda não possui contatos favoritos!")
        return

    for contato in favoritos:
        print(f"""
Nome: {contato['nome']}
Telefone: {contato['telefone']}
E-mail: {contato['email']}
------------------------------
""")


def exibir_menu():
    print("""
    ==============================
          AGENDA DE CONTATOS
    ==============================

    1 - Adicionar contato
    2 - Editar contato
    3 - Deletar contato
    4 - Favoritar contato
    5 - Listar contatos
    6 - Listar favoritos
    0 - Sair

    ==============================
    """)


while True:
    exibir_menu()

    try:
        escolha = int(input("Escolha uma opção: "))

        if escolha == 1:
            adicionar_contato()

        elif escolha == 2:
            editar_contato()

        elif escolha == 3:
            deletar_contato()

        elif escolha == 4:
            favoritar_contato()

        elif escolha == 5:
            listar_contatos()

        elif escolha == 6:
            listar_favoritos()

        elif escolha == 0:
            print("\nSaindo da agenda. Até mais!")
            break

        else:
            print("\nOpção não reconhecida!")

    except ValueError:
        print("\nDigite apenas números!")
