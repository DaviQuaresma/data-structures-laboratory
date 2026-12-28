class Node:
    __data: str
    __left: Node | None
    __right: Node | None
    
    def __init__(self, data: str) -> None:
        self.__data = data
        self.__left = None
        self.__right = None
        