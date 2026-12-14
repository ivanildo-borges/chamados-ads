# Chamados ADS

- Por: Cicero Ivanildo Borges Alves

## Objetivo

API REST desenvolvida em Python com Flask para a disciplina de Programação para Web. A API permite verificar o funcionamento do serviço, cadastrar, consultar, atualizar e excluir chamados. Os registros são persistidos em um banco SQLite e continuam disponíveis após reiniciar o servidor.

## Sobre o projeto

Uma equipe de TI recebe solicitações como “impressora sem conexão” e “computador não inicia”. Cada chamado tem identificação, descrição, solicitante, prioridade e andamento; a API permite cadastrar, consultar, atualizar e excluir esses registros. Os dados ficam em um arquivo SQLite local.

## Tecnologias

- **Python 3.14 ou superior**: linguagem do projeto, conforme `pyproject.toml`.
- **Flask**: framework que fornece as rotas HTTP e as respostas da API.
- **Flasgger**: gera a especificação OpenAPI/Swagger a partir das descrições das rotas e disponibiliza a Swagger UI para explorar e executar as operações.
- **SQLite (`sqlite3`)**: banco de dados relacional embutido, usado para persistir os chamados em `instance/chamados.sqlite`. O módulo `sqlite3` faz parte da biblioteca padrão do Python.
- **uv**: gerenciador de projeto e dependências Python. Usa `pyproject.toml` para declarar dependências e `uv.lock` para registrar versões reproduzíveis. Ao contrário de manter apenas um `requirements.txt`, também pode criar e sincronizar o ambiente virtual do projeto.

## Requisitos

- Python 3.14 ou superior.
- SQLite, acessado pelo módulo `sqlite3` incluído no Python; não requer instalação ou servidor de banco separado.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) para a instalação recomendada.

## Instalação e execução com uv

No terminal, a partir da pasta do projeto, instale/sincronize as dependências e inicialize o banco:

```bash
uv sync --locked
uv run flask --app app init_db
```

O comando `init_db` cria as tabelas definidas em `schema.sql`. Ele pode ser executado novamente sem apagar os chamados existentes. Para iniciar o servidor Flask:

```bash
uv run flask --app app run
```

O Flask exige o subcomando `run` para iniciar o servidor; sem ele, o comando retorna `Missing command`. O servidor ficará disponível em `http://127.0.0.1:5000`. Para recarga automática durante o desenvolvimento:

```bash
uv run flask --app app run --debug
```

`uv sync --locked` instala as dependências declaradas no projeto e cria ou atualiza o ambiente virtual local (`.venv`), respeitando o arquivo de lock. O `uv run` executa os comandos nesse ambiente.

### Banco de dados SQLite

O projeto usa o SQLite por meio do módulo `sqlite3`, que já faz parte da biblioteca padrão do Python. Não é necessário instalar ou executar um servidor de banco separado, como seria necessário com sistemas como PostgreSQL ou MySQL. O arquivo do banco é criado em `instance/chamados.sqlite`; a pasta `instance/` e o banco local não devem ser enviados ao Git.

SQLite é uma alternativa simples e leve para este projeto: os dados ficam em um único arquivo local, facilitando a configuração e o desenvolvimento. Para aplicações com muitos acessos simultâneos, operação distribuída ou administração centralizada, um SGBD cliente-servidor pode ser mais adequado.


### Gerenciamento de dependências com uv

Como o `uv` é o gerenciador de dependências do projeto, recomenda-se utilizá-lo para adicionar ou remover bibliotecas, em vez do `pip install` tradicional.

**Adicionar uma dependência:**

```bash
uv add nome_da_dependencia
```

Exemplo: `uv add flask-cors`.

**Remover uma dependência:**

```bash
uv remove nome_da_dependencia
```

Exemplo: `uv remove flask-cors`.

Esses comandos atualizam automaticamente o `pyproject.toml` e o `uv.lock`, mantendo as dependências registradas e sincronizadas com o ambiente virtual `.venv`.

**Observação:** Não é necessário ativar manualmente o ambiente virtual para utilizar os comandos do `uv`. Mantenha os arquivos `pyproject.toml` e `uv.lock` versionados no Git para que outros desenvolvedores possam reproduzir o ambiente do projeto.


## Instalação e execução sem uv

Com Python 3.14 ou superior instalado, crie e ative um ambiente virtual e instale o projeto:

```bash
python -m venv .venv
```

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
flask --app app init_db
flask --app app run
```

No macOS ou Linux:

```bash
source .venv/bin/activate
python -m pip install -e .
flask --app app init_db
flask --app app run
```

Mantenha o ambiente virtual ativado ao executar os comandos `flask`.

## Usando a API

Com o servidor em execução, a API estará disponível em `http://127.0.0.1:5000`.

### Endpoints

| Método | Endpoint | Descrição | Resposta |
|---|---|---|---|
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{chamado_id}` | Busca um chamado pelo identificador | `200 OK` ou `404 Not Found` |
| `PUT` | `/chamados/{chamado_id}` | Atualiza titulo, descricao, solicitante, status e prioridade de um chamado existente | `200 OK` ou `404 Not Found` |
| `DELETE` | `/chamados/{chamado_id}` | Exclui um chamado existente, sem corpo na resposta | `204 No Content` ou `404 Not Found` |

O parâmetro `chamado_id` é um inteiro. O `POST` recebe `titulo`, `descricao`, `solicitante` e `prioridade`; a API define `status` inicialmente como `aberto`. O `PUT` recebe os cinco campos editáveis (`titulo`, `descricao`, `solicitante`, `status` e `prioridade`), atualiza o registro existente e preserva seu ID. Para um ID inexistente, `GET`, `PUT` e `DELETE` retornam `404` com uma mensagem JSON. Uma exclusão bem-sucedida responde `204` sem conteúdo.

### Documentação interativa com Flasgger

O Flasgger usa os blocos YAML nas docstrings das funções de rota para descrever tags, parâmetros, corpos JSON, exemplos e respostas, e os publica como documentação interativa:

- Swagger UI: <http://127.0.0.1:5000/apidocs/>
- Especificação JSON: <http://127.0.0.1:5000/apispec_1.json>

Na Swagger UI, abra a operação desejada, selecione **Try it out**, preencha o corpo e/ou o parâmetro `chamado_id` e pressione **Execute**. A interface envia a requisição ao servidor local e mostra o status e a resposta. Reiniciar o servidor não apaga os registros; para começar com um banco vazio, siga a orientação na seção [Banco de dados SQLite](#banco-de-dados-sqlite).

### Verificar a API

```http
GET http://127.0.0.1:5000/
```

Resposta:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### Cadastrar um chamado

No Postman, crie uma requisição `POST` para `http://127.0.0.1:5000/chamados`. Na aba **Body**, selecione **raw** e o formato **JSON**, e informe:

```json
{
  "titulo": "PDV não está abrindo",
  "descricao": "O programa Ponto De Vendas não está abrindo",
  "solicitante": "Ivan",
  "prioridade": "alta"
}
```

O Postman enviará o corpo com `Content-Type: application/json`. Clique em **Send**. A resposta esperada (`201 Created`) é:

```json
{
  "mensagem": "Chamado criado com sucesso",
  "chamado": {
    "id": 1,
    "titulo": "PDV não está abrindo",
    "descricao": "O programa Ponto De Vendas não está abrindo",
    "solicitante": "Ivan",
    "prioridade": "alta",
    "status": "aberto"
  }
}
```

### Consultar chamados

Para listar todos os chamados, selecione o método `GET`, informe `http://127.0.0.1:5000/chamados` e clique em **Send**.

```http
GET http://127.0.0.1:5000/chamados
```

Para consultar um chamado pelo identificador, use `GET` com `http://127.0.0.1:5000/chamados/1`:

```http
GET http://127.0.0.1:5000/chamados/1
```

Se o identificador não existir, a API retorna `404 Not Found`:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

Os chamados são armazenados no arquivo SQLite e permanecem disponíveis após reiniciar o servidor. Para começar com um banco vazio, remova o arquivo local `instance/chamados.sqlite` e execute novamente o comando de inicialização; não é necessário fazer isso para iniciar o servidor normalmente.

### Atualizar um chamado

Envie `PUT` para o caminho do chamado existente. Todos os campos editáveis devem ser informados; o ID não faz parte do corpo e não é alterado.

```http
PUT http://127.0.0.1:5000/chamados/1
Content-Type: application/json
```

```json
{
  "titulo": "PDV voltou a falhar",
  "descricao": "O programa fecha ao abrir o relatório",
  "solicitante": "Ivan",
  "status": "em atendimento",
  "prioridade": "alta"
}
```

Uma atualização bem-sucedida retorna `200 OK` com a mensagem e o chamado atualizado. Se o ID não existir, retorna `404 Not Found`.

### Excluir um chamado

Envie `DELETE` para o caminho do chamado existente:

```http
DELETE http://127.0.0.1:5000/chamados/1
```

Uma exclusão bem-sucedida retorna `204 No Content` sem corpo. Se o ID não existir, retorna `404 Not Found` com a mensagem de erro em JSON.

## Estrutura do projeto

```text
chamados-ads/
├── .gitignore
├── .python-version
├── app.py
├── db.py
├── LICENSE
├── pyproject.toml
├── README.md
├── schema.sql
├── TESTES.md
├── uv.lock
├── src/
│   └── chamados_ads/
│       └── __init__.py
└── instance/
    └── chamados.sqlite  (criado localmente; ignorado pelo Git)
```

Arquivos e diretórios gerados localmente, como `.venv/`, `__pycache__/`, configurações privadas `.env.*` e bancos de dados locais, não devem ser versionados. O arquivo `.env.example` pode ser mantido no repositório como modelo sem segredos.

## Para que serve cada arquivo

- **`.gitignore`**: exclui do Git ambientes virtuais, arquivos temporários, caches e dados locais.
- **`.python-version`**: indica a versão de Python usada pelo projeto e reconhecida pelo uv.
- **`app.py`**: cria a aplicação Flask, configura o Flasgger e define as rotas documentadas de chamados.
- **`db.py`**: configura a conexão SQLite por requisição, o fechamento da conexão e o comando de inicialização do banco.
- **`LICENSE`**: contém os termos de licença do projeto.
- **`schema.sql`**: contém o SQL para criar a tabela de chamados.
- **`pyproject.toml`**: identifica o projeto, declara a versão mínima de Python, as dependências e a configuração de empacotamento.
- **`README.md`**: apresenta o projeto e explica instalação, execução e uso.
- **`TESTES.md`**: registra os resultados dos testes manuais executados pela Swagger UI.
- **`uv.lock`**: fixa as versões resolvidas das dependências para instalações consistentes; deve ser versionado junto com `pyproject.toml`.

## Como funciona a aplicação Flask

Em `app.py`, `app = Flask(__name__)` cria a aplicação que o comando `flask --app app` carrega; o banco é configurado em `instance/chamados.sqlite` e conectado por `db.py`. O `Swagger(app, template=...)` registra os metadados e schemas globais. As docstrings de cada rota contêm a documentação OpenAPI lida pelo Flasgger para gerar `/apispec_1.json` e a interface `/apidocs/`.

O decorator `@app.get("/")` associa a função `inicio()` à rota `/` para requisições HTTP **GET**. Quando um cliente acessa essa rota, a função retorna um dicionário Python com `mensagem`. O Flask converte automaticamente esse dicionário em uma resposta JSON.

As rotas usam `POST` para cadastrar, `GET` para listar ou consultar, `PUT` para atualizar e `DELETE` para excluir. Todas as operações trabalham com o SQLite usando consultas parametrizadas. A atualização preserva o ID e retorna o registro atualizado; a exclusão bem-sucedida responde `204` sem corpo.
