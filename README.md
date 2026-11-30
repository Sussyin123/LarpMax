# Sistema de Cadastro Acadêmico

**Equipe:** Pitica Tech🔥🔥🔥

## Componentes
* Luís Eduardo 
* Guilherme Oliveira 
* Marcelo Henrique 
* Daniel de Almeida 

## sobre o Projeto
Sistema de gerenciamento acadêmico desenvolvido em **Python** aplicando os quatro pilares da Programação Orientada a Objetos (**Abstração, Encapsulamento, Herança e Polimorfismo**) integrados a um banco de dados relacional **SQLite** por meio do padrão arquitetural **DAO (Data Access Object)**.

### Funcionalidades
* **Create (`cadastrarPessoa`):** Cadastro de `Aluno` (com matrícula) e `Professor` (com disciplina) reaproveitando a superclasse abstrata `Pessoa` via `super().__init__()`.
* **Read (`Listar` e `buscar_pessoa`):** Listagem geral com saída polimórfica (`SeApresentar()`) e busca filtrada por ID, nome ou matrícula.
* **Update (`atualizar`):** Edição de nome, idade e altura de registros existentes no banco de dados.
* **Delete (`deletar`):** Remoção permanente de registros pelo ID.

##  Como Executar o Projeto

### Pré-requisitos
* **Python 3.8** ou superior instalado na máquina (o módulo `sqlite3` já vem embutido na biblioteca padrão do Python, não sendo necessário instalar pacotes externos).

### Passo a Passo
1. Clone o repositório e acesse a pasta `src/`:
   ```bash
   git clone [https://github.com/](https://github.com/)Sussyin123/LarpMax.git
   cd LarpMax/sistema-cadastro-academico/src

2. Execute a aplicação principal via terminal:

   **Windows**
   ```bash

    python main.py

**Linux ou maczin**
                      ```bash
    
    python3 main.py

3 Banco de Dados Automático: Na primeira execução, o sistema executará o script `database/schema.sql` e criará automaticamente o arquivo `database/academico.db` com a tabela pessoas pronta para uso.

## Estrutura do Repositório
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
