from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, nome: str, idade: int, altura: float, id_pessoa: int = None):
        self.__id = id_pessoa
        self.__nome = nome
        self.__idade = idade
        self.__altura = altura

    @property
    def id(self): return self.__id

    @id.setter
    def id(self, valor): self.__id = valor

    @property
    def nome(self): return self.__nome

    @nome.setter
    def nome(self, valor): self.__nome = valor

    @property
    def idade(self): return self.__idade

    @idade.setter
    def idade(self, valor): self.__idade = valor

    @property
    def altura(self): return self.__altura

    @altura.setter
    def altura(self, valor): self.__altura = valor

    @abstractmethod
    def SeApresentar(self) -> str:
        pass
