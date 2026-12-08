# Testes manuais da API de chamados

Os testes foram executados pela Swagger UI em `http://127.0.0.1:5000/apidocs/`, após iniciar o servidor sem recarga automática e com a lista em memória vazia. Os IDs abaixo são os retornados pelos cadastros desta execução.

| Passo | Operação executada | Resultado esperado | Resultado observado | Resultado |
|---|---|---|---|---|
| 1 | `GET /chamados` antes de cadastrar | `200` e `[]` | `200`; corpo `[]`. | Sucesso |
| 2 | Dois `POST /chamados` com dados diferentes | `201` em ambos, IDs distintos e status `aberto` | Ambos responderam `201`; IDs `1` e `2`, diferentes, com status `aberto`. Corpos enviados abaixo. | Sucesso |
| 3 | `GET /chamados` | `200` com os dois registros | `200`; retornou os chamados `1` e `2` com os dados cadastrados. | Sucesso |
| 4 | `GET /chamados/1` e `GET /chamados/2` | `200` e os respectivos chamados | Ambos responderam `200`; cada resposta correspondeu ao ID consultado. | Sucesso |
| 5 | `PUT /chamados/1` | `200`, mesmo ID e campos atualizados | `200`; retornou o ID `1` com os cinco campos atualizados. Corpo enviado abaixo. | Sucesso |
| 6 | Consultar novamente `GET /chamados/1` e `GET /chamados/2` | Primeiro atualizado; segundo preservado | Ambos responderam `200`; chamado `1` manteve ID e novos dados; chamado `2` permaneceu inalterado. | Sucesso |
| 7 | `DELETE /chamados/1` | `204` sem corpo | `204`; a Swagger UI não exibiu corpo da resposta. | Sucesso |
| 8 | `GET /chamados/1` após excluir | `404` com mensagem JSON | `404`; corpo `{"mensagem":"Chamado não encontrado"}`. | Sucesso |
| 9 | `GET /chamados` após excluir | `200` contendo apenas o segundo chamado | `200`; retornou somente o chamado `2`. | Sucesso |
| 10 | `PUT /chamados/999999` e `DELETE /chamados/999999` | Ambos `404`, sem alterar os registros existentes | Ambos responderam `404` com `{"mensagem":"Chamado não encontrado"}`. Nova listagem respondeu `200` e continuou contendo somente o chamado `2`. Corpo do `PUT` abaixo. | Sucesso |

## Corpos JSON enviados

Primeiro cadastro:

```json
{
  "titulo": "Notebook sem ligar",
  "descricao": "Equipamento nao liga apos conectar carregador",
  "solicitante": "Maria Silva",
  "prioridade": "alta"
}
```

Segundo cadastro:

```json
{
  "titulo": "Impressora sem conexao",
  "descricao": "Impressora nao aparece na rede do setor",
  "solicitante": "Joao Souza",
  "prioridade": "media"
}
```

Atualização do chamado `1`:

```json
{
  "titulo": "Notebook nao inicia",
  "descricao": "Equipamento nao liga mesmo com outro carregador",
  "solicitante": "Maria Silva",
  "status": "em atendimento",
  "prioridade": "critica"
}
```

Atualização do ID inexistente `999999`:

```json
{
  "titulo": "Registro inexistente",
  "descricao": "Teste de ID inexistente",
  "solicitante": "QA",
  "status": "aberto",
  "prioridade": "baixa"
}
```

## Verificações adicionais

- `GET /` pela Swagger UI respondeu `200` com `{"mensagem":"API de chamados em funcionamento"}`.
- A Swagger UI e a especificação `/apispec_1.json` carregaram com sucesso. Foi removido um erro JavaScript de inicialização causado pela configuração OAuth nula padrão do Flasgger; a sequência CRUD registrada acima foi executada depois dessa correção e de um novo início do servidor.
