import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from models.aluno import Aluno
from models.professor import Professor
from dao.pessoa_dao import PessoaDAO


def menu():
    dao = PessoaDAO()
    while True:
        print("\n=== SISTEMA DE CADASTRO ACADEMICO (PYTHON + DAO) ===")
        print("1 - Cadastrar Aluno")
        print("2 - Cadastrar Professor")
        print("3 - Listar todos")
        print("4 - Buscar por ID, Nome ou Matricula")
        print("5 - Atualizar Cadastro (por ID)")
        print("6 - Remover Cadastro (por ID)")
        print("0 - Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            nome = input("Nome do Aluno: ")
            idade = int(input("Idade: "))
            altura = float(input("Altura (ex: 1.75): "))
            matricula = input("Matricula: ")
            dao.cadastrarPessoa(Aluno(nome, idade, altura, matricula))

        elif opcao == "2":
            nome = input("Nome do Professor: ")
            idade = int(input("Idade: "))
            altura = float(input("Altura (ex: 1.80): "))
            disciplina = input("Disciplina: ")
            dao.cadastrarPessoa(Professor(nome, idade, altura, disciplina))

        elif opcao == "3":
            pessoas = dao.Listar()
            if not pessoas:
                print("Nenhum registro encontrado.")
            for p in pessoas:
                print(p.SeApresentar())

        elif opcao == "4":
            termo = input("Digite ID, Nome ou Matricula: ")
            encontrados = dao.buscar_pessoa(termo)
            if not encontrados:
                print("Nenhum registro encontrado.")
            for p in encontrados:
                print(p.SeApresentar())

        elif opcao == "5":
            id_p = int(input("ID do registro a atualizar: "))
            nome = input("Novo Nome: ")
            idade = int(input("Nova Idade: "))
            altura = float(input("Nova Altura: "))
            dao.atualizar(id_p, nome, idade, altura)

        elif opcao == "6":
            id_p = int(input("ID do registro a remover: "))
            dao.deletar(id_p)

        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opcao invalida!")


if __name__ == "__main__":
    menu()
