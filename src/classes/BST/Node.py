from __future__ import annotations
class Node:
    __data: int
    __left: Node | None
    __right: Node | None

    def __init__(self, data: int) -> None:
        self.__data = data
        self.__left = None
        self.__right = None
        
    def __str__(self) -> str:
        return f"Node(data='{self.__data}')"

    @property
    def left(self) -> Node | None:
        return self.__left
    
    @left.setter
    def left(self, node: Node):
        self.__left = node

    @property
    def right(self) -> Node | None:
        return self.__right
    
    @right.setter
    def right(self, node: Node):
        self.__right = node
    
    @property
    def data(self) -> int:
        return self.__data
