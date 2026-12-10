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
        print(f"Nó vinculado: {self.__next}")
        print(f"Conteudo do Nó: {self.__data}")
        
    # Adicionando o método __str__ na classe Node, qualquer print(self.__next) vai exibir automaticamente o conteúdo legível do nó em vez do endereço de memória.
    def __str__(self) -> str:
        return f"Node(data='{self.__data}')"
    
    # Semelhante a um Getter do Java
    @property
    def next(self) -> Node | None:
        return self.__next
  
    # Semelhante a um Setter do Java
    @next.setter
    def next(self, next: Node) -> Node | None:
        self.__next = next