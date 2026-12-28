from __future__ import annotations
from Node import Node

# 1. Objetivo
# Implementar uma Árvore Binária de Busca (Binary Search Tree — BST) manualmente em Python, compreendendo sua propriedade de ordenação, operações fundamentais, travessias e complexidade.

# 2. Especificação — HashTable v1
# Classe: 
# - Node
# - BinarySearchTree

# 3. Restrições
# - Utilizar Python puro.
# - Não utilizar bibliotecas que implementem árvores de busca.
# - Implementar manualmente os algoritmos de inserção, busca, remoção e travessia.
# - Utilizar OOP para encapsular a estrutura.
# - Utilizar referências entre objetos Node para construir a árvore.
# - Utilizar type hints.
# - Tratar corretamente árvores vazias e operações com valores inexistentes.
# - Criar testes com unittest.
# - Não utilizar estruturas auxiliares que substituam a lógica da árvore.

# 4. Regras de funcionamento
# A BST deve respeitar a seguinte propriedade:
# - Valores menores que um nó devem ficar à esquerda.
# - Valores maiores que um nó devem ficar à direita.
# - Cada nó pode possuir, no máximo, dois filhos.

class BinarySearchTree:
    __root: Node | None
    __length: int

    def __init__(self):
        self.__length = 0
        self.__root = None
    
    def insert(self, data: str):
        """
        Insere um novo valor na árvore, respeitando a propriedade BST
        """
            
    def search(self, data: str):
        """
        Busca um valor e informa se ele existe
        """
        
    def remove(self, data: str):
        """
        Remove um nó, preservando a propriedade BST
        """
        
     
    def in_order(self):
        """
        Retorna os valores em ordem crescente
        """
    
    def pre_order(self):
        """
        Retorna os valores na ordem raiz, esquerda e direita
        """
        
    def post_order(self):
        """
        Retorna os valores na ordem esquerda, direita e raiz
        """
        
    def is_empty(self):
        """
        Verifica se a árvore está vazia
        """
        
    def size(self):
        """
        Retorna a quantidade de nós armazenados
        """
        