from src.classes.Stack import Stack

def exe():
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
        print("10 - Sair")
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
                    print(f"A lista tem {stack.size()} elementos")
                    continue
            case 5:
                print(f"A lista tem {stack.size()} elementos")
            case 6:
                print(f"Esses são todos os elementos da lista: {stack.all()}")
            case 10:
                print("Saindo...")
                break
                
if __name__ == "__main__":
    exe()