from __future__ import annotations
from src.classes.Node import Node

# Especificação — LinkedList v1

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
        """
        
        if not data.strip():
            print("O input está vazio, operação cancelada!")
            return

        new_node = Node(data.upper())

        if not self.__tail and not self.__head:
            self.__tail = new_node
            self.__head = new_node
            self.__increase_length()
            return

        if self.__tail:
            old_tail = self.__tail
            old_tail.next = new_node
            
            self.__tail = new_node
            
            self.__increase_length()
            return

    def prepend(self, data: str):
        """
        Adiciona um elemento ao início
        """
        
        if not data.strip():
            print("O input está vazio, operação cancelada!")
            return

        new_node = Node(data.upper())

        if not self.__tail and not self.__head:
            self.__tail = new_node
            self.__head = new_node
            self.__increase_length()
            return

        if self.__head:
            new_node.next = self.__head
            self.__head = new_node
            self.__increase_length()
            return

    def insert(self, value: str, id: int):
        """
        Insere em uma posição específica
        """
        
        if not value.strip():
            print("O input está vazio, operação cancelada!")
            return
        
        if id > self.size():
            print(f"O indice escolhido ({id}) não existe na lista")
            return
        
        new_node = Node(value.upper())
        index: int = 0
        
        first_node = self.__head
        aux_node = first_node
        previous_node = None

        while aux_node is not None:
            if id == index:
                print(f"Previous Node: {previous_node}")
                print(f"Aux Node: {aux_node}")
                new_node.next = aux_node
                
                if id == self.size():
                    new_node.next = self.__tail
                    self.__tail = new_node
                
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
        """
        
        if id > self.size() and id >= 0:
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
    
    def find(self, id: int):
        """
        Procura um elemento e retorna o nó encontrado ou None
        """
        
        if id > self.size():
            print(f"O indice escolhido ({id}) não existe na lista")
            return
        
        index: int = 0
        
        first_node = self.__head
        aux_node = first_node

        while aux_node is not None:
            if id == index:
                print(f"Valor do nó encontrado no indice: {id}")
                print(aux_node.check_node())
                return
                
            index += 1
            aux_node = aux_node.next

    def is_empty(self) -> bool:
        """
        Informa se a lista está vazia
        """
        
        return self.__length == 0
        
    def size(self) -> int:
        """
        Retorna a quantidade de elementos
        """
        
        return self.__length

    def to_list(self) -> list:
        """
        Retorna os valores em uma lista Python
        """
        new_list = []
        
        first_node = self.__head
        aux_node = first_node
    
        while aux_node is not None:
            new_list.append(aux_node.data)
            aux_node = aux_node.next
            
        print(new_list)
        
        return new_list

    def see_list(self):
        """
        Visualiza os elementos e seus parentes
        """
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