from __future__ import annotations
from src.classes.Node import Node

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


class LinkedList:
    __head: Node | None
    __tail: Node | None
    __length: int

    def __init__(self):
        self.__head = None
        self.__tail = None
        self.__length = 0
        return

    def append(self, data: str):
        """
        Adiciona um elemento ao final

        Args:
            data: str
        """

        new_node = Node(data)

        if not self.__tail and not self.__head:
            self.__tail = new_node
            self.__head = new_node
            self.__increase_length()
            new_node.check_node()
            return

        if self.__tail:
            old_tail = self.__tail
            old_tail.next = new_node
            
            self.__tail = new_node
            
            self.__increase_length()
            new_node.check_node()
            return

    def prepend(self, data: str):
        """
        Adiciona um elemento ao início

        Args:
            data: str
        """

        new_node = Node(data)

        if not self.__tail and not self.__head:
            self.__tail = new_node
            self.__head = new_node
            self.__increase_length()
            new_node.check_node()
            return

        if self.__head:
            new_node.next = self.__head
            self.__head = new_node
            self.__increase_length()
            new_node.check_node()
            return


    def insert(self, value: str, id: int):
        """
        Insere em uma posição específica

        Args:
            value: str
            id: int
        """
        
        if id > self.size():
            print(f"O indice escolhido ({id}) não existe na lista")
            return
        
        
        new_node = Node(value)
        index: int = 0
        
        first_node = self.__head
        aux_node = first_node
        previous_node = None

        while aux_node is not None:
            if id == index:
                print(f"Previous Node: {previous_node}")
                print(f"Aux Node: {aux_node}")
                new_node.next = aux_node
                
                if previous_node is None:
                    self.__head = new_node
                else:
                    previous_node.next = new_node
                    
                self.__increase_length()
                return
                
            index += 1
            previous_node  = aux_node
            aux_node = aux_node.next

    def remove(self, id: int):
        """
        Remove a primeira ocorrência do valor

        Args:
            None

        Returns:
            Bool
        """
        if id > self.size():
            print(f"O indice escolhido ({id}) não existe na lista")
            return
            
        index: int = 0
        
        first_node = self.__head
        aux_node = first_node
        previous_node = None

        while aux_node is not None:
            if id == index:
                print(f"Previous Node: {previous_node}")
                print(f"Aux Node: {aux_node}")
                
                if previous_node is None:
                    self.__head = aux_node.next
                else:
                    previous_node.next = aux_node.next
                    
                self.__decrease_length()
                return
                
            index += 1
            previous_node = aux_node
            aux_node = aux_node.next
    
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

    def is_empty(self) -> bool:
        """
        Informa se a lista está vazia

        Returns:
            Bool
        """
        
        return False if not self.size() else True
        

    def size(self) -> int:
        """
        Retorna a quantidade de elementos

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
        return self.__length

    def to_list(self):
        """
        Retorna os valores em uma lista Python

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """

    def see_list(self):
        first_node = self.__head
        aux_node = first_node

        while aux_node is not None:
            aux_node.check_node()
            aux_node = aux_node.next


    @property
    def length(self) -> int:
        return self.__length
    
    def __increase_length(self):
        self.__length = self.__length + 1

    def __decrease_length(self):
        self.__length = self.__length - 1