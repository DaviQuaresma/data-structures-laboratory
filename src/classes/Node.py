# Especificação — Node v1 ( nó individual da LinkedList )

# Atributos

# data: valor armazenado.
# next: referência para o próximo nó, inicialmente None.

class Node():
    __data: str
    __next: None | Node
    
    def __init__(self, data: str):
        self.__next = None
        self.__data = data
        
    def add_node(self, next: Node):
        self.__next = next
        
    def check_node(self):
        print(f"Nó vinculado: {self.__next}")
        print(f"Conteudo do Nó: {self.__data}")