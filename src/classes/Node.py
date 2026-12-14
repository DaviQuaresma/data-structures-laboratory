from __future__ import annotations

# Especificação — Node v1 ( nó individual da LinkedList )

# Atributos

# data: valor armazenado.
# next: referência para o próximo nó, inicialmente None.

class Node():
    __data: str
    __next: Node | None
    
    def __init__(self, data: str):
        self.__next = None
        self.__data = data
        
    def check_node(self):
        print(f"Nó: {self.__data} está vinculado ao nó {self.__next}")
        
    # Adicionando o método __str__ na classe Node, qualquer print(self.__next) vai exibir automaticamente o conteúdo legível do nó em vez do endereço de memória.
    def __str__(self) -> str:
        return f"Node(data='{self.__data}')"
    
    # Semelhante a um Getter do Java
    @property
    def next(self) -> Node | None:
        return self.__next
  
    # Semelhante a um Setter do Java
    @next.setter
    def next(self, next: Node | None):
        self.__next = next
    
    @property
    def data(self) -> str | None:
        return self.__data
  