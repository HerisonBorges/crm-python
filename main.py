from repositories.cliente_sqlite_repository import ClienteSQLiteRepository
from services.cliente_service import ClienteService


repository = ClienteSQLiteRepository()
service = ClienteService(repository)

while True:
    print("\n--- CRM ---")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Atualizar status")
    print("4 - Excluir cliente")
    print("5 - Buscar cliente por nome")
    print("6 - Filtrar por status")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        telefone = input("Digite o telefone: ")

        sucesso = service.cadastrar_cliente(nome, telefone)

        if sucesso:
            print("Cliente cadastrado com sucesso!")
        else:
            print("Cliente já existe!")

    elif opcao == "2":
        clientes = service.listar_clientes()

        if len(clientes) == 0:
            print("Nenhum cliente cadastrado.")
        else:
            for i, cliente in enumerate(clientes):
                print(f"{i} - Nome: {cliente.nome} | Telefone: {cliente.telefone} | Status: {cliente.status}")

    elif opcao == "3":
        clientes = service.listar_clientes()

        if len(clientes) == 0:
            print("Nenhum cliente cadastrado.")
        else:
            for i, cliente in enumerate(clientes):
                print(f"{i} - {cliente.nome} ({cliente.status})")

            indice = int(input("Escolha o cliente: "))

            print("1 - Novo lead")
            print("2 - Contato feito")
            print("3 - Negociação")
            print("4 - Fechado")
            print("5 - Perdido")

            escolha = input("Novo status: ")

            status_map = {
                "1": "Novo lead",
                "2": "Contato feito",
                "3": "Negociação",
                "4": "Fechado",
                "5": "Perdido"
            }

            if escolha in status_map:
                sucesso = service.atualizar_status(indice, status_map[escolha])

                if sucesso:
                    print("Status atualizado!")
                else:
                    print("Cliente inválido")
            else:
                print("Opção inválida")

    elif opcao == "4":
        clientes = service.listar_clientes()

        if len(clientes) == 0:
            print("Nenhum cliente cadastrado.")
        else:
            for i, cliente in enumerate(clientes):
                print(f"{i} - {cliente.nome} ({cliente.status})")

            indice = int(input("Escolha o cliente para excluir: "))
            sucesso = service.excluir_cliente(indice)

            if sucesso:
                print("Cliente excluído com sucesso!")
            else:
                print("Cliente inválido")

    elif opcao == "5":
        nome = input("Digite o nome para buscar: ")
        encontrados = service.buscar_cliente_por_nome(nome)

        if len(encontrados) == 0:
            print("Nenhum cliente encontrado.")
        else:
            for i, cliente in enumerate(encontrados):
                print(f"{i} - Nome: {cliente.nome} | Telefone: {cliente.telefone} | Status: {cliente.status}")

    elif opcao == "6":
        print("1 - Novo lead")
        print("2 - Contato feito")
        print("3 - Negociação")
        print("4 - Fechado")
        print("5 - Perdido")

        escolha = input("Escolha o status: ")

        status_map = {
            "1": "Novo lead",
            "2": "Contato feito",
            "3": "Negociação",
            "4": "Fechado",
            "5": "Perdido"
        }

        if escolha in status_map:
            filtrados = service.filtrar_clientes_por_status(status_map[escolha])

            if len(filtrados) == 0:
                print("Nenhum cliente encontrado.")
            else:
                for i, cliente in enumerate(filtrados):
                    print(f"{i} - Nome: {cliente.nome} | Telefone: {cliente.telefone} | Status: {cliente.status}")
        else:
            print("Opção inválida")

    elif opcao == "7":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")