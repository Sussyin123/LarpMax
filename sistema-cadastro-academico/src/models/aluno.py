from models.pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, nome: str, idade: int, altura: float, matricula: str, id_pessoa: int = None):
        super().__init__(nome, idade, altura, id_pessoa)
        self.__matricula = matricula

    @property
    def matricula(self): return self.__matricula

    @matricula.setter
    def matricula(self, valor): self.__matricula = valor

    def SeApresentar(self) -> str:
        return f"[ID: {self.id}] [ALUNO] Nome: {self.nome} | Idade: {self.idade} | Altura: {self.altura}m | Matrícula: {self.matricula}"
        
