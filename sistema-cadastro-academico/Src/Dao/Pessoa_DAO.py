# pessoa_dao.py
from pessoa import Pessoa

class PessoaDAO:
    def __init__(self):
        # Simula um banco de dados em memória armazenando por CPF
        self._db = {}

    def inserir(self, pessoa: Pessoa) -> bool:
        """Insere uma nova pessoa se o CPF ainda não estiver cadastrado."""
        if pessoa.cpf in self._db:
            return False  # Já existe
        self._db[pessoa.cpf] = pessoa
        return True

    def buscar_por_cpf(self, cpf: str) -> Pessoa | None:
        """Busca uma pessoa pelo CPF."""
        return self._db.get(cpf)

    def listar_todas(self) -> list[Pessoa]:
        """Retorna uma lista com todas as pessoas cadastradas."""
        return list(self._db.values())

    def remover(self, cpf: str) -> bool:
        """Remove uma pessoa do registro pelo CPF."""
        if cpf in self._db:
            del self._db[cpf]
            return True
        return False
      
