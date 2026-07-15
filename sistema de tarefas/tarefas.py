import sqlite3
class Tarefas:
    def __init__(self, banco = 'tarefas.db'):
        self.__banco = banco
        self.criar_tabela ()


    def conectar(self):
        return sqlite3.connect(self.__banco)
    
    def criar_tabela(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("""
                      CREATE TABLE IF NOT EXISTS tarefas(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL UNIQUE,
                       descricao  TEXT NOT NULL,
                       estado TEXT NOT NULL)
                       """)
        conn.commit()
        conn.close()

    def cadastrar_tarefas(self,nome,descricao):
        conn = self.conectar()
        cursor = conn.cursor()
        if nome == '':
            print('o nome da tarefa não pode ficar vazio')
        else:
            if descricao == '':
                print('a descrição da tarefa não pode ficar vazia')
            else:
                try:
                    cursor.execute(
                        "INSERT INTO tarefas(nome, descricao, estado) VALUES(?,?,?)",
                        (nome, descricao,'nao concluida',)
                    )
                    print('tarefa cadastrada com sucesso')
                    conn.commit()
                except sqlite3.IntegrityError:
                    print('a tarefa ja existe')
                conn.close()

    def listar(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome, descricao, estado FROM tarefas")
        tarefas = cursor.fetchall()
        if  not tarefas:
            print('nenhuma tarefa cadastrada')
        else:
            for nome, descricao,  estado in tarefas:
                print(f'nome: {nome} | descrição: {descricao} | estado: {estado}')
            conn.close()

    def concluir_tarefa(self,nome):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute(
            """
           UPDATE  tarefas
           SET estado = ?
           WHERE nome = ?
            """,
            ('concluido',nome)
        )
        if cursor.rowcount == 0:
            print('a tarefa não foi encontrada')
        else:
            print('tarefa concluida com sucesso')
            conn.commit()
        conn.close()

    def listar_concluidas(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute('SELECT nome, descricao, estado FROM tarefas WHERE estado = ?',
                       ('concluido',)
                       )
        concluidas = cursor.fetchall()
        if not concluidas:
            print('nenhuma tarefa foi concluida')
        else:
            for nome, descricao, estado in concluidas:
                print(f'nome: {nome} | descrição: {descricao} | estado: {estado}')
        conn.close()

    def lista_nao_concluidas(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute('SELECT nome, descricao, estado FROM tarefas WHERE estado = ?',
                       ('nao concluida',)
                       )
        nao_concluidas = cursor.fetchall()
        if not nao_concluidas:
            print('nehuma tarefa cadastrada ou todas ja foram concluidas')
        else:
            for nome, descricao, estado in nao_concluidas:
                print(f'nome: {nome} | descrição: {descricao} | estado: {estado}')

        conn.close()

    def remover(self,nome):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tarefas WHERE nome = ?",
                       (nome,)
                       )
        if cursor.rowcount == 0:
            print('a tarefa não foi encontrada')
        else:
            print('tarefa removida com sucesso')
            conn.commit()
        conn.close()
    
    def marca_nao_concluido(self,nome):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute(
            """
           UPDATE  tarefas
           SET estado = ?
           WHERE nome = ?
            """,
            ('nao concluida',nome)
        )
        if cursor.rowcount == 0:
            print('a tarefa não foi encontrada')
        else:
            print('a tarefa foi marcada como nao concluida')
            conn.commit()
        conn.close()

    def buscar(self,nome):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome, descricao, estado FROM tarefas WHERE nome = ?",
                       (nome,)
                       )
        encontrado = cursor.fetchall()
        if not encontrado:
            print('a tarefa não foi encontrada')
        else:
            for nome, descricao, estado in encontrado:
                print(f'nome: {nome} | descricao: {descricao} | estado: {estado}')

        conn.close()
      
       

    