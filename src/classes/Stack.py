# Especificação — Stack v1 ( Utiliza LIFO )

# Método	Comportamento

# push(item)	Adiciona ao topo
# pop()	        Remove e retorna o topo
# peek()	    Retorna o topo sem remover
# is_empty()	Retorna True ou False
# size()	    Retorna a quantidade

# Restrições:

# - Implementar usando list do Python.
# - Não utilizar queue ou deque.
# - Não permitir acesso arbitrário aos elementos pela interface pública.
# - pop() e peek() devem lançar IndexError quando a pilha estiver vazia.


class Stack():
    
    # Construct
    def __init__(self):
        self.__items = []
    
    def push(self, item) -> int:
        """
        Adiciona um item de tipo qualquer na lista

        Args:
            item (any): Valor do item

        Returns:
            item: Item adicionado
        """
        
        self.__items.append(item)
        
        return item
    
    def pop(self) -> bool:
           """
           Remove o ultimo item da lista
   
           Args:
               None
   
           Returns:
               Bool
           """
           
           return self.__items.pop(-1)
  
    def peek(self) -> int:
        """
        Adiciona um item de tipo qualquer na lista

        Args:
            None

        Returns:
            int: Valor do indice topo
        """
        
        return self.__items[-1]
   
    def is_empty(self) -> bool:
        """
        Adiciona um item de tipo qualquer na lista

        Args:
            None

        Returns:
            Bool
        """
        
        return True if len(self.__items) <= 0 else False
   
    def size(self) -> int:
        """
        Adiciona um item de tipo qualquer na lista

        Args:
            None

        Returns:
            int: Tamanho da lista
        """
        
        return len(self.__items)
   
    def all(self) -> list:
        """
        Retorna a lista lista

        Args:
            None

        Returns:
            items: Lista dos items adicionados
        """
        
        return self.__items
        