# Sistema de Cadastro Acadêmico 🎓🐍

**Equipe:** Pitica Tech  
**Instituição:** IFMA - Campus Santa Inês  
**Tecnologias:** Python 3, SQLite, Arquitetura DAO, UML  

## 👥 Integrantes
* [Nome Completo do Integrante 1 - Líder]
* [Nome Completo do Integrante 2]
* [Nome Completo do Integrante 3]
* [Nome Completo do Integrante 4]

## 📋 Sobre o Projeto
Sistema de gerenciamento acadêmico desenvolvido em **Python** aplicando os quatro pilares da Programação Orientada a Objetos (**Abstração, Encapsulamento, Herança e Polimorfismo**) integrados a um banco de dados relacional **SQLite** por meio do padrão arquitetural **DAO (Data Access Object)**.

### Funcionalidades Implementadas (CRUD Completo)
* **Create (`cadastrarPessoa`):** Cadastro de `Aluno` (com matrícula) e `Professor` (com disciplina) reaproveitando a superclasse abstrata `Pessoa` via `super().__init__()`.
* **Read (`Listar` e `buscar_pessoa`):** Listagem geral com saída polimórfica (`SeApresentar()`) e busca filtrada por ID, nome ou matrícula.
* **Update (`atualizar`):** Edição de nome, idade e altura de registros existentes no banco de dados.
* **Delete (`deletar`):** Remoção permanente de registros pelo ID.

## 📂 Estrutura do Repositório
```text
sistema-cadastro-academico/
├── README.md
├── database/
│   └── schema.sql          # Script de criação da tabela 'pessoas'
├── docs/uml/
│   └── diagrama_classes.png # Diagrama de Classes UML
└── src/
    ├── models/
    │   ├── __init__.py
    │   ├── pessoa.py       # Superclasse abstrata (ABC)
    │   ├── aluno.py        # Subclasse Aluno
    │   └── professor.py    # Subclasse Professor
    ├── dao/
    │   ├── __init__.py
    │   ├── conexao.py      # Módulo de conexão SQLite com tratamento de exceções
    │   └── pessoa_dao.py   # Operações CRUD no banco de dados
    └── main.py             # Interface de linha de comando (CLI) em loop
