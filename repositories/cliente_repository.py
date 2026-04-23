import json

class ClienteRepository:
    def __init__(self):
        self.clientes = []
        self.carregar()

    def adicionar(self, cliente):
        self.clientes.append(cliente)
        self.salvar()

    def listar(self):
        return self.clientes

    def remover(self, indice):
        if 0 <= indice < len(self.clientes):
            self.clientes.pop(indice)
            self.salvar()
            return True
        else:
            return False
        
    def buscar_por_nome(self, nome):
        encontrados = []

        nome = nome.lower()

        for cliente in self.clientes:
            if nome in cliente.nome.lower():
                encontrados.append(cliente)

        return encontrados
    

    def salvar(self):
        dados = []

        for cliente in self.clientes:
            dados.append({
                "nome": cliente.nome,
                "telefone": cliente.telefone,
                "status": cliente.status
            })

        with open("clientes.json", "w") as arquivo:
            json.dump(dados, arquivo)


    def carregar(self):
        try:
            with open("clientes.json", "r") as arquivo:
                dados = json.load(arquivo)

                for item in dados:
                    from models.cliente import Cliente
                    cliente = Cliente(item["nome"], item["telefone"], item["status"])
                    self.clientes.append(cliente)
        except:
            pass


    def existe_por_nome(self, nome):
        for cliente in self.clientes:
            if cliente.nome.lower() == nome.lower():
                return True
        return False
    

    def filtrar_por_status(self, status):
        filtrados = []

        for cliente in self.clientes:
            if cliente.status == status:
                filtrados.append(cliente)

        return filtrados