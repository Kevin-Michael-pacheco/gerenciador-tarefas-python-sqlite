from tarefas import Tarefas
t = Tarefas()

def menu():
    while True:
        print('===== MENU =====')
        print('1 - criar tarefa')
        print('2 - listar tarefas')
        print('3 - concluir tarefa')
        print('4 - listar tarefas concluidas')
        print('5 - listar tarefas não concluidas')
        print('6 - remover tarefa')
        print('7 - marcar não concluido')
        print('8 - buscar tarefa pelo nome')
        print('9 - sair')
        op = input('digite a opção que deseja: ').strip()
        if op == '1':
             nome = input('digite o nome da tarefa: ').strip()
             descricao = input('digite a descrição da tarefa: ').strip()
             t.cadastrar_tarefas(nome, descricao)
        
        elif op == '2':
            t.listar()

        elif op == '3':
            nome_tarefa = input('digite o nome da tarefa que deseja concluir: ').strip()
            t.concluir_tarefa(nome_tarefa)
        
        elif op == '4':
            t.listar_concluidas()
        
        elif op == '5':
            t.lista_nao_concluidas()

        elif op == '6':
            nome_remover = input('digite o nome da tarefa que deseja remover: ').strip()
            t.remover(nome_remover)
        
        elif op == '7':
            tarefa_nome = input('digite o nome da tarefa que deseja marca como não concluida: ')
            t.marca_nao_concluido(tarefa_nome)
        
        elif op == '8':
            tarefa_procurada = input('digite o nome da tarefa que deseja encontrar: ').strip()
            t.buscar(tarefa_procurada)

        elif op == '9':
            print('programa encerrado')
            break
        else:
            print('ERRO.Opção invalida')

menu()
