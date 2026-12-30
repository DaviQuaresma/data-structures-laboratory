from src.classes.Stack import Stack
from src.classes.Queue import Queue
from src.classes.LinkedList.LinkedList import LinkedList
from src.classes.BST.BinarySerchTree import BinarySearchTree
from src.classes.HashTable import HashTable

def exe():
    option = 0
    
    while True:
        print("\n=========================")
        print("Escolha uma estrutura de dados")
        print("=========================")
        print("1 - Stack (Pilha)")
        print("2 - Queue (Fila)")
        print("3 - LinkedList (Lista encadeada)")
        print("4 - HashTable (Tabela chave/valor)")
        print("5 - BST (Arvore de busca binaria)")
        print("0 - Sair")
        print("=========================")
        option = int(input("Escolha: "))
        print("=========================\n")

        if option is None:
            continue

        match option:
            case 1:
                option = 0
                stack = Stack()
                
                while True:
                    print("\n=========================")
                    print("Escolha uma operação")
                    print("=========================")
                    print("1 - Adicionar item")
                    print("2 - Remover ultimo item")
                    print("3 - Retorna o topo da lista")
                    print("4 - Verificar se está vazio")
                    print("5 - Tamanho da lista")
                    print("6 - Items da lista")
                    print("7 - Voltar")
                    print("=========================")
                    option = int(input("Escolha: "))
                    print("=========================\n")
            
                    if option is None:
                        continue
                    
                    match option:
                        case 1:
                            value = input("Que valor você vai adicionar no array ?\n")
                            stack.push(value)
                        case 2:
                            item_removed = stack.pop()
                            print(f"Item removido: {item_removed}")
                        case 3:
                            print(f"Topo da lista: {stack.peek()}")
                        case 4:
                            if stack.is_empty():
                                print("A lista está vazia")
                                continue
                            else:
                                print(f"A lista não ta vazia")
                                continue
                        case 5:
                            print(f"A lista tem {stack.size()} elementos")
                        case 6:
                            print(f"Esses são todos os elementos da lista: {stack.all()}")
                        case 7:
                            print("Voltando...")
                            break
            case 2:
                option = 0
                queue = Queue()
                
                while True:
                    print("\n=========================")
                    print("Escolha uma operação")
                    print("=========================")
                    print("1 - Adicionar item")
                    print("2 - Remover ultimo item")
                    print("3 - Retorna o primeiro item da fila")
                    print("4 - Verificar se está vazio")
                    print("5 - Tamanho da fila")
                    print("6 - Items da fila")
                    print("7 - Voltar")
                    print("=========================")
                    option = int(input("Escolha: "))
                    print("=========================\n")
            
                    if option is None:
                        continue
                    
                    match option:
                        case 1:
                            value = input("Que valor você vai adicionar no array ?\n")
                            queue.enqueue(value)
                        case 2:
                            item_removed = queue.dequeue()
                            print(f"Item removido: {item_removed}")
                        case 3:
                            print(f"Topo da fila: {queue.front()}")
                        case 4:
                            if queue.is_empty():
                                print("A fila está vazia")
                                continue
                            else:
                                print(f"A fila não ta vazia")
                                continue
                        case 5:
                            print(f"A fila tem {queue.size()} elementos")
                        case 6:
                            print(f"Esses são todos os elementos da fila: {queue.all()}")
                        case 7:
                            print("Voltando...")
                            break
            case 3:
                option = 0
                linked_list = LinkedList()
                
                while True:
                    print("\n=========================")
                    print("Escolha uma operação")
                    print("=========================")
                    print("1 - Adicionar um nó no começo")
                    print("2 - Adicionar um nó no final")
                    print("3 - Adicionar em uma posição especifica")
                    print("4 - Ver lista")
                    print("5 - Remover um elemento")
                    print("6 - Ver o valor de um nó pelo id")
                    print("7 - Converter em lista (list)")
                    print("8 - Voltar")
                    print("=========================")
                    option = int(input("Escolha: "))
                    print("=========================\n")
            
                    if option is None:
                        continue
                    
                    match option:
                        case 1:
                            value = str(input("Escreva o valor do novo nó: "))
                            linked_list.prepend(value)
                        case 2:
                            value = str(input("Escreva o valor do novo nó: "))
                            linked_list.append(value)
                        case 3:
                            value = str(input("Escreva o valor do novo nó: "))
                            index = int(input("Escreva a posição em index para adicionar o nó: "))
                            linked_list.insert(value, index)
                        case 4:
                            linked_list.see_list()
                        case 5:
                            index = int(input("Escreva o id do nó para remove-lo: "))
                            linked_list.remove(index)
                        case 6:
                            index = int(input("Escreva o id do nó para ver seu valor e posição: "))
                            
                            result = linked_list.find(index)
                            
                            if not result:
                                print("Conteudo não encontrado!")
                            else:
                                print(f"Conteudo por id: {result}")    
                            
                        case 7:
                            linked_list.to_list()
                        case 8:
                            print("Voltando...")
                            break
            case 4:
                option = 0
                hash_table = HashTable()
                
                while True:
                    print("\n=========================")
                    print("Escolha uma operação")
                    print("=========================")
                    print("1 - Inserir ou Atualizar um par")
                    print("2 - Recupera o valor pela chave")
                    print("3 - Remove um elemento pela chave")
                    print("4 - Valida se a chave existe")
                    print("5 - Retorna as chaves armazenadas")
                    print("6 - Retorna os valores armazenados")
                    print("8 - Voltar")
                    print("=========================")
                    option = int(input("Escolha: "))
                    print("=========================\n")
            
                    if option is None:
                        continue
                    
                    match option:
                        case 1:
                            key = str(input("Selecione ou crie a chave: "))
                            value = str(input("Escreva o valor da chave: "))
                            hash_table.insert(key, value)
                        case 2:
                            key = str(input("Digite uma chave para ver seu valor: "))
                            result = hash_table.get(key)
                            print(f"Valor de retorno: {result}")
                        case 3:
                            key = str(input("Digite uma chave para remover: "))
                            result = hash_table.delete(key)
                            print("Removido!" if result else "Chave não existe!")
                        case 4:
                            key = str(input("Digite uma chave para verificar: "))
                            result = hash_table.contains(key)
                            print("Existe!" if result else "Não existe!")
                        case 5:
                            result = hash_table.keys()
                            print(f"Valor de retorno: {result}")
                        case 6:
                            result = hash_table.values()
                            print(f"Valor de retorno: {result}")
                        case 8:
                            print("Voltando...")
                            break
            case 5:
                option = 0
                binary_search_tree = BinarySearchTree()
                
                while True:
                    print("\n=========================")
                    print("Escolha uma operação")
                    print("=========================")
                    print("1 - Insere um novo valor na árvore, respeitando a propriedade BST")
                    print("2 - Busca um valor e informa se ele existe")
                    print("3 - Remove um nó, preservando a propriedade BST")
                    print("4 - Retorna os valores em ordem crescente")
                    print("5 - Retorna os valores na ordem raiz, esquerda e direita")
                    print("6 - Retorna os valores na ordem esquerda, direita e raiz")
                    print("7 - Verifica se a árvore está vazia")
                    print("8 - Retorna a quantidade de nós armazenados")
                    print("9 - Voltar")
                    print("=========================")
                    option = int(input("Escolha: "))
                    print("=========================\n")
            
                    if option is None:
                        continue
                    
                    match option:
                        case 1:
                            data = int(input("Qual é o valor do Nó ?\n"))
                            binary_search_tree.insert(data)
                        case 2:
                            data = int(input("Digite o valor do nó para achar ele: "))
                            result = binary_search_tree.search(data)
                            print(f"Encontrado: {result}" if result else "Não encontrado!")
                        case 3:
                            data = int(input("Digite o valor do nó para remover: "))
                            result = binary_search_tree.remove(data)
                            print("Removido!" if result else "Nó não existe!")
                        case 4:
                            data = int(input("Digite uma chave para verificar: "))
                            result = binary_search_tree.in_order()
                            print(f"Valor de retorno: {result}")
                        case 5:
                            result = binary_search_tree.pre_order()
                            print(f"Valor de retorno: {result}")
                        case 6:
                            result = binary_search_tree.post_order()
                            print(f"Valor de retorno: {result}")
                        case 6:
                            result = binary_search_tree.is_empty()
                            print("Vazio!" if result else f"Não está vazio")
                        case 6:
                            result = binary_search_tree.size()
                            print(f"Tamanho: {result}")
                        case 8:
                            print("Voltando...")
                            break
            case 0:
                print("Saindo...")
                break
                
if __name__ == "__main__":
    exe()