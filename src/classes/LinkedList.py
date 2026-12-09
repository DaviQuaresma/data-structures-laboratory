from Node import Node

# Especificação — LinkedList v1 ( Utiliza FIFO )

# Implementar uma lista simplesmente encadeada (Singly Linked List)

# Atributos

# head: referência para o primeiro nó.
# tail: referência para o último nó.
# length: quantidade de elementos.

# Método	Comportamento

# append(data)	        Adiciona um elemento ao final
# prepend(data)	        Adiciona um elemento ao início
# insert(index, data)	Insere em uma posição específica
# remove(data)	        Remove a primeira ocorrência do valor
# find(data)	        Procura um elemento e retorna o nó encontrado ou None
# get(index)	        Retorna o valor da posição informada
# is_empty()	        Informa se a lista está vazia
# size()	            Retorna a quantidade de elementos
# to_list()	            Retorna os valores em uma lista Python

# Restrições:

# Não utilizar list, deque ou outras estruturas nativas para armazenar os elementos.
# Utilizar referências entre objetos Node.
# Implementar manualmente o encadeamento.
# Não permitir acesso arbitrário aos nós pela interface pública.
# Manter head, tail e length consistentes.
# Não utilizar bibliotecas externas.

class LinkedList():
    __head: Node
    __tail: Node
    __length: int
    
    def __init__(self):
        return
        
    def append(self, item):
        """
        Adiciona um elemento ao final

        Args:
            item (int): Valor do item

        Returns:
            bool
        """
        
        
    def prepend(self):
        """
        Adiciona um elemento ao início

        Args:
            None

        Returns:
            item: Primeiro item da fila
        """
        
        
    def insert(self):
        """
        Insere em uma posição específica

        Args:
            None

        Returns:
            item: primeiro da fila
        """
        
        
    def remove(self):
        """
        Remove a primeira ocorrência do valor

        Args:
            None

        Returns:
            Bool
        """
        
   
    def find(self):
        """
        Procura um elemento e retorna o nó encontrado ou None

        Args:
            None

        Returns:
            int: Tamanho da lista
        """
        
   
    def get(self):
        """
        Retorna o valor da posição informada

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
    
    def is_empty(self):
        """
        Informa se a lista está vazia

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
    
    def size(self):
        """
        Retorna a quantidade de elementos

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
    
    def to_list(self):
        """
        Retorna os valores em uma lista Python
        
        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
        