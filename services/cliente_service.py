from models.cliente import Cliente


class ClienteService:
    def __init__(self, repository):
        self.repository = repository

    def cadastrar_cliente(self, nome, telefone):
        if self.repository.existe_por_nome(nome):
            return False

        status = "Novo lead"
        cliente = Cliente(nome, telefone, status)
        self.repository.adicionar(cliente)
        return True

    def listar_clientes(self):
        return self.repository.listar()

    def atualizar_status(self, indice, novo_status):
        clientes = self.repository.listar()
        
        if 0 <= indice < len(clientes):
            clientes[indice].status = novo_status
            return True
        else:
            return False

    def excluir_cliente(self, indice):
        return self.repository.remover(indice)
    
    def buscar_cliente_por_nome(self, nome):
        return self.repository.buscar_por_nome(nome)
    
    def filtrar_clientes_por_status(self, status):
        return self.repository.filtrar_por_status(status)