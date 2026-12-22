from __future__ import annotations
import hashlib

# 1. Objetivo
# Implementar uma tabela hash manualmente em Python, utilizando arrays/listas como estrutura interna de armazenamento.

# 2. Especificação — HashTable v1
# Classe: HashTable

# Atributos
# Atributo	Responsabilidade
# capacity	Capacidade inicial da tabela
# buckets	Estrutura interna de armazenamento
# length	Quantidade de pares chave/valor

# Métodos
# Método	Comportamento
# insert(key, value)	Insere ou atualiza um par
# get(key)	Recupera o valor pela chave
# remove(key)	Remove um elemento pela chave
# contains(key)	Verifica se uma chave existe
# hash_function(key)	Calcula o índice da chave
# keys()	Retorna as chaves armazenadas
# values()	Retorna os valores armazenados

# 3. Restrições
# - Utilizar Python puro.
# - Não utilizar dict como armazenamento interno.
# - Não utilizar bibliotecas externas.
# - Implementar manualmente a função hash.
# - Utilizar OOP para encapsular a estrutura.
# - Implementar tratamento de colisões.
# - Criar testes com unittest.

class HashTable:
    __capacity: int
    __buckets: list[list[tuple[str, str | int]]] 
    __length: int

    def __init__(self, capacity: int = 2):
        self.__length = 0
        self.__capacity = capacity
        self.__buckets = [[] for _ in range(self.capacity)]
        return
    
    def insert(self, key: str, value: str | int) -> None:
        index = self.__sha_function(key)
        
        # Atualiza
        for i, (k, v) in enumerate(self.__buckets[index]):
            if k == key:
                self.__buckets[index][i] = (key, value)
                return
        
        # Cria
        self.__buckets[index].append((key, value))
        self.length = True
        
        # A regra de negocio do redimencionamento vai ser dobrar de tamanho caso esteja a 75% de carga
        load = self.length / self.capacity
        percentage_rule = 75 / 100
        
        if load >= percentage_rule:
            self.__rehashing()
            
            
    def get(self, key: str) -> str | int | None:
        index = self.__sha_function(key)
        item = self.__buckets[index]
        
        for k, value in item:
            if k == key:
                return value
        
        return None
    
    def contains(self, key: str) -> bool:
        index = self.__sha_function(key)
        item = self.__buckets[index]
        
        for k, value in item:
            if k == key:
                return True
        
        return False
     
    def keys(self) -> list:
        keys_list = []
        
        for i in self.__buckets:
            if not i:
                continue
            else:
                keys_list.append(i[0][0])
                
        return keys_list
    
    def values(self) -> list:
        
        values_list = []
        
        for i in self.__buckets:
            if not i:
                continue
            else:
                values_list.append(i[0][1])
                                
        return values_list

    def delete(self, key: str) -> bool | None:
        index = self.__sha_function(key)
                
        for i, (k, v) in enumerate(self.__buckets[index]):
            if k == key:
                self.__buckets[index].pop(i)
                self.length = False
                return True
            
        return None
    
    # Implemente o algoritimo SHA, ele garante que entradas parecidas não gerem colisões na redistribuição do array
    def __sha_function(self, key: str) -> int:
        # 1. Gera o hash SHA-256 em formato hexadecimal
        sha_hex = hashlib.sha256(key.encode("utf-8")).hexdigest()
        
        # 2. Converte o hexadecimal (base 16) para um inteiro
        hash_int = int(sha_hex, 16)
           
        # 3. Usa o módulo para garantir que o índice caiba no array
        return hash_int % self.capacity
    
    def __rehashing(self) -> None:
        #Guardando dados antigos
        old_arr = self.__buckets
        
        # Atualizando hash com novo tamanho
        self.capacity = 2
        self.__buckets = [[] for _ in range(self.capacity)]
        
        for item in old_arr:
            for key, value in item:
                index = self.__sha_function(key)
                self.__buckets[index].append((key, value))
        
        
    @property
    def length(self) -> int:
        return self.__length
    
    @length.setter
    def length(self, increase: bool) -> None:
        if increase:
            self.__length = self.__length + 1
        else:
            self.__length = self.__length - 1
        
    @property
    def capacity(self) -> int:
        return self.__capacity
    
    @capacity.setter
    def capacity(self, value: int = 2) -> None:
            self.__capacity = self.__capacity * value  
  