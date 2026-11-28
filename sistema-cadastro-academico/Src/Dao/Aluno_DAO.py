from aluno import Aluno
from pessoa_dao import PessoaDAO

# Instanciando o DAO
dao = PessoaDAO()

# Criando um aluno (que herda de Pessoa)
aluno = Aluno(nome="Carlos Silva", idade=20, cpf="987.654.321-99", matricula="2026002", curso="Engenharia")

# Salvando no DAO
dao.inserir(aluno)

# Buscando o aluno cadastrado
encontrado = dao.buscar_por_cpf("987.654.321-99")
if encontrado:
    print("Pessoa encontrada:")
    print(encontrado.exibir_dados())
  
