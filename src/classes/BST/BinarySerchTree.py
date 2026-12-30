from __future__ import annotations
from src.classes.BST.Node import Node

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
    
    def insert(self, data: int):
        """
        Insere um novo valor na árvore, respeitando a propriedade BST
        """
        
        new_node = Node(data)
        
        if not self.__root:
            self.__root = new_node
            self.__length = self.__length + 1
            return
        
        current_node = self.__root
        
        while current_node:
            
            if new_node.data < current_node.data:
                print(f"Atual é maior: {current_node.data}")
                print(f"O novo é menor: {new_node.data}")
                print(f"Valor a esquerda do atual: {current_node.left}")
                
                if current_node.left:
                    current_node = current_node.left
                else:
                    current_node.left = new_node
                    self.__length = self.__length + 1
                    break
                    
               
            elif new_node.data > current_node.data:
                print(f"Atual é menor: {current_node.data}")
                print(f"O novo é maior: {new_node.data}")
                print(f"Valor a direita do atual: {current_node.right}")
                
                if current_node.right:
                    current_node = current_node.right
                else:
                    current_node.right = new_node
                    self.__length = self.__length + 1
                    break
                    
            else:
                print("duplicado")
                break
        
    def __temp(self, n: bool) -> str:
        return "Descendo para esquerda" if not n else "Descendo para direita"
        
            
    def search(self, data: int) -> int | None:
        """
        Busca um valor e informa se ele existe
        """
        
        level = 0
        
        if not self.__root:
            print("Não tem nós nessa arvore")
            return
        
        if data == self.__root.data:
            print("Valor encontrado!")
            print(f"O valor de busca ({data}) é igual ao valor da raiz ({self.__root})")
            return data
        
        current_node = self.__root
        
        while current_node:
            
            if data == current_node.data:
                print("Valor encontrado!")
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n")
                return data
            
            elif data < current_node.data:
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n{self.__temp(False)}\n")
                
                if current_node.left:
                    current_node = current_node.left
                    level = level + 1
                else:
                    break
                
            elif data > current_node.data:
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n{self.__temp(True)}\n")
                
                if current_node.right:
                    current_node = current_node.right
                    level = level + 1
                else:
                    break
                    
            else:
                print("Valor não encontrado na arvore")
                return
        
    # Lida com três cenários: 
    #  - remover uma folha (apenas apaga)
    #  - remover um nó com um filho (substitui pelo filho) 
    #  - ou remover um nó com dois filhos (substitui pelo sucessor in-order, o menor valor da subárvore direita, ou pelo predecessor).
    def remove(self, data: int):
        """
        Remove um nó, preservando a propriedade BST
        """
    
        level = 0
            
        if not self.__root:
            print("Não tem nós nessa arvore")
            return
        
        if data == self.__root.data:
            print("Valor encontrado!")
            print(f"O valor de busca ({data}) é igual ao valor da raiz ({self.__root})")
            
            edge_left = self.__root.left
            edge_right = self.__root.right
               
            print(f"Left antes: {self.__root.left}")
            print(f"Right antes: {self.__root.right}")
            
            if edge_left and not edge_right:
                self.__root = edge_left
                print(f"Left depois: {self.__root.left}")
                print(f"Right depois: {self.__root.right}")
         
            if edge_right and not edge_left:
                self.__root = edge_right
                print(f"Left depois: {self.__root.left}")
                print(f"Right depois: {self.__root.right}")
            
            return data
        
        current_node = self.__root
        
        while current_node:
            
            if data == current_node.data:
                edge_left = current_node.left
                edge_right = current_node.right
                print("Valor encontrado!")
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n")
                return data
            
            elif data < current_node.data:
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n{self.__temp(False)}\n")
                
                if current_node.left:
                    current_node = current_node.left
                    level = level + 1
                else:
                    break
                
            elif data > current_node.data:
                print(f"Valor de busca: {data}\nValor comparado: {current_node.data}\nNivel de busca {level}\n{self.__temp(True)}\n")
                
                if current_node.right:
                    current_node = current_node.right
                    level = level + 1
                else:
                    break
                    
            else:
                print("Valor não encontrado na arvore")
                return
        
     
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
        