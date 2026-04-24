import sqlite3


class ClienteSQLiteRepository:
    def __init__(self):
        self.criar_tabela()

    def conectar(self):
        return sqlite3.connect("crm.db")

    def criar_tabela(self):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        conexao.commit()
        conexao.close()


    def adicionar(self, cliente):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "INSERT INTO clientes (nome, telefone, status) VALUES (?, ?, ?)",
            (cliente.nome, cliente.telefone, cliente.status)
        )

        conexao.commit()
        conexao.close()


    def listar(self):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT nome, telefone, status FROM clientes")
        dados = cursor.fetchall()

        conexao.close()

        from models.cliente import Cliente

        clientes = []

        for nome, telefone, status in dados:
            clientes.append(Cliente(nome, telefone, status))

        return clientes
    

    def existe_por_nome(self, nome):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT id FROM clientes WHERE LOWER(nome) = LOWER(?)",
            (nome,)
        )

        resultado = cursor.fetchone()

        conexao.close()

        if resultado is None:
            return False
        else:
            return True
        
    def atualizar_status(self, indice, novo_status):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "UPDATE clientes SET status = ? WHERE id = ?",
            (novo_status, indice + 1)
        )

        conexao.commit()
        conexao.close()

        return True
    

    def remover(self, indice):
        clientes = self.listar()

        if 0 <= indice < len(clientes):
            id_banco = indice + 1

            conexao = self.conectar()
            cursor = conexao.cursor()

            cursor.execute(
                "DELETE FROM clientes WHERE id = ?",
                (id_banco,)
            )

            conexao.commit()
            conexao.close()

            return True
        else:
            return False
        


    def buscar_por_nome(self, nome):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT nome, telefone, status FROM clientes WHERE LOWER(nome) LIKE LOWER(?)",
            (f"%{nome}%",)
        )

        dados = cursor.fetchall()
        conexao.close()

        from models.cliente import Cliente

        clientes = []

        for nome, telefone, status in dados:
            clientes.append(Cliente(nome, telefone, status))

        return clientes
    

    def filtrar_por_status(self, status):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT nome, telefone, status FROM clientes WHERE status = ?",
            (status,)
        )

        dados = cursor.fetchall()
        conexao.close()

        from models.cliente import Cliente

        clientes = []

        for nome, telefone, status in dados:
            clientes.append(Cliente(nome, telefone, status))

        return clientes