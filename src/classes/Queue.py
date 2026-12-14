# Especificação — Queue v1 ( Utiliza FIFO )

# Implementar uma fila que respeite a política FIFO (First In, First Out): o primeiro elemento inserido deve ser o primeiro a sair.

# Método	Comportamento

# enqueue(item)	    Adiciona um elemento ao final da fila
# dequeue()	        Remove e retorna o primeiro elemento
# front()	        Retorna o primeiro elemento sem removê-lo
# is_empty()	    Retorna True ou False
# size()	        Retorna a quantidade de elementos    

# Restrições:

# Implementar utilizando list do Python.
# Não utilizar queue ou deque.
# Encapsular os dados em uma classe Queue.
# Não permitir acesso arbitrário aos elementos pela interface pública.
# dequeue() e front() devem lançar IndexError quando a fila estiver vazia.
# Não utilizar pop(0) como solução definitiva: queremos observar o custo dessa operação e pensar na eficiência da estrutura.

class Queue():
    
    def __init__(self):
        self.__items = []
        
    def enqueue(self, item) -> bool:
        """
        Adiciona um elemento ao final da fila
        """
        
        self.__items.append(item)
        
        return True
        
    def dequeue(self) -> int:
        """
        Remove e retorna o primeiro elemento
        """
        
        return self.__items.pop(0)
        
        
    def front(self) -> int:
        """
        Retorna o primeiro elemento sem removê-lo
        """
        
        return self.__items[0]
        
    def is_empty(self) -> bool:
        """
        Adiciona um item de tipo qualquer na lista
        """
        
        return True if len(self.__items) <= 0 else False
   
    def size(self) -> int:
        """
        Devolve o tamanho da lista
        """
        
        return len(self.__items)
   
    def all(self) -> list:
        """
        Retorna a lista
        """
        
        return self.__items
        