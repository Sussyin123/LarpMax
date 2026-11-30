from models.pessoa import Pessoa

class Professor(Pessoa):
    def __init__(self, nome: str, idade: int, altura: float, disciplina: str, id_pessoa: int = None):
        super().__init__(nome, idade, altura, id_pessoa)
        self.__disciplina = disciplina

    @property
    def disciplina(self):
        return self.__disciplina

    @disciplina.setter
    def disciplina(self, valor):
        self.__disciplina = valor

    def SeApresentar(self) -> str:
        return (f"[ID: {self.id}] [PROFESSOR] Nome: {self.nome} | "
                f"Idade: {self.idade} | Altura: {self.altura}m | "
                f"Disciplina: {self.disciplina}")
