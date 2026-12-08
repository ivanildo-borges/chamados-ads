# Chamados ADS

- Por: Cicero Ivanildo Borges Alves

## Objetivo

API REST desenvolvida em Python com Flask para a disciplina de Programação para Web. A API permite verificar o funcionamento do serviço, cadastrar chamados e consultar todos os chamados ou um chamado pelo identificador. Os registros são mantidos somente enquanto o servidor estiver em execução.

## Sobre o projeto

Uma equipe de TI recebe solicitações como “impressora sem conexão” e “computador não inicia”. Cada chamado tem identificação, descrição e andamento; a API permite cadastrar, consultar, atualizar e excluir esses registros. Os dados ficam somente na memória do processo e são apagados quando o servidor reinicia.

## Tecnologias

- **Python 3.14 ou superior**: linguagem do projeto, conforme `pyproject.toml`.
- **Flask**: framework que fornece as rotas HTTP e as respostas da API.
- **Flasgger**: gera a especificação OpenAPI/Swagger a partir das descrições das rotas e disponibiliza a Swagger UI para explorar e executar as operações.
- **uv**: gerenciador de projeto e dependências Python. Usa `pyproject.toml` para declarar dependências e `uv.lock` para registrar versões reproduzíveis. Ao contrário de manter apenas um `requirements.txt`, também pode criar e sincronizar o ambiente virtual do projeto.

## Requisitos

- Python 3.14 ou superior.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) para a instalação recomendada.

## Instalação e execução com uv

No terminal, a partir da pasta do projeto:

```bash
uv sync --locked
uv run flask run
```

`uv sync` instala as dependências declaradas no projeto e cria ou atualiza o ambiente virtual local (`.venv`), respeitando o arquivo de lock. `uv run` executa o Flask nesse ambiente. O servidor de desenvolvimento ficará disponível, por padrão, em `http://127.0.0.1:5000`.

Para iniciar o servidor com recarga automática durante o desenvolvimento:

```bash
uv run flask run --debug
```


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
flask run
```

No macOS ou Linux:

```bash
source .venv/bin/activate
python -m pip install -e .
flask run
```

O Flask detecta o `app.py` na pasta atual. Também é possível indicar explicitamente a aplicação com `flask --app app run`. Mantenha o ambiente virtual ativado ao executar `flask run`.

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

Na Swagger UI, abra a operação desejada, selecione **Try it out**, preencha o corpo e/ou o parâmetro `chamado_id` e pressione **Execute**. A interface envia a requisição ao servidor local e mostra o status e a resposta. Para testar o fluxo com dados vazios, reinicie o servidor antes de começar; os registros são voláteis e não devem ser apagados por uma recarga durante a sequência.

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

Os chamados são armazenados temporariamente em uma lista na memória da aplicação. Ao reiniciar o servidor, os registros são apagados.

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
├── LICENSE
├── pyproject.toml
├── README.md
├── TESTES.md
├── uv.lock
└── src/
    └── chamados_ads/
        └── __init__.py
```

Arquivos e diretórios gerados localmente, como `.venv/`, `__pycache__/`, configurações privadas `.env.*` e bancos de dados locais, não devem ser versionados. O arquivo `.env.example` pode ser mantido no repositório como modelo sem segredos.

## Para que serve cada arquivo

- **`.gitignore`**: exclui do Git ambientes virtuais, arquivos temporários, caches e dados locais.
- **`.python-version`**: indica a versão de Python usada pelo projeto e reconhecida pelo uv.
- **`app.py`**: cria a aplicação Flask, configura o Flasgger e define as rotas documentadas de chamados.
- **`LICENSE`**: contém os termos de licença do projeto.
- **`pyproject.toml`**: identifica o projeto, declara a versão mínima de Python, as dependências e a configuração de empacotamento.
- **`README.md`**: apresenta o projeto e explica instalação, execução e uso.
- **`TESTES.md`**: registra os resultados dos testes manuais executados pela Swagger UI.
- **`uv.lock`**: fixa as versões resolvidas das dependências para instalações consistentes; deve ser versionado junto com `pyproject.toml`.
- **`src/chamados_ads/__init__.py`**: inicializa o pacote Python e contém o ponto de entrada de linha de comando configurado no projeto. Esse comando é separado do servidor Flask.

## Como funciona a aplicação Flask

Em `app.py`, `from flask import Flask, request` importa a aplicação e o acesso ao corpo da requisição. `app = Flask(__name__)` cria a instância que o comando `flask run` localiza; `Swagger(app, template=...)` registra os metadados e schemas globais. As docstrings de cada rota contêm a documentação OpenAPI lida pelo Flasgger para gerar `/apispec_1.json` e a interface `/apidocs/`.

O decorator `@app.get("/")` associa a função `inicio()` à rota `/` para requisições HTTP **GET**. Quando um cliente acessa essa rota, a função retorna um dicionário Python com `mensagem`. O Flask converte automaticamente esse dicionário em uma resposta JSON.

As rotas usam `POST` para cadastrar, `GET` para listar ou consultar, `PUT` para atualizar e `DELETE` para excluir. A aplicação mantém os dados em uma lista na memória, sem banco de dados; a atualização localiza e altera apenas o chamado informado, e a exclusão bem-sucedida não envia corpo.
