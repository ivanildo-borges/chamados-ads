# Testes da API de chamados

## Validação CRUD com SQLite

As operações foram verificadas com o cliente de testes do Flask e um arquivo SQLite temporário, isolado do banco local do projeto.

| Operação | Resultado observado |
|---|---|
| Executar `init_db` e consultar `GET /chamados` sem registros | Inicialização concluída; `GET` respondeu `200` com `[]`. |
| Cadastrar com `POST /chamados` | Respondeu `201`, gerou ID pelo SQLite e definiu o status inicial como `aberto`. |
| Atualizar com `PUT /chamados/{id}` e consultar novamente | Respondeu `200`; os campos foram persistidos e o ID permaneceu igual. |
| Executar `init_db` novamente e consultar o chamado | O registro continuou disponível; a inicialização não apagou os dados. |
| Atualizar um ID inexistente | Respondeu `404` com mensagem JSON. |
| Excluir com `DELETE /chamados/{id}` | Respondeu `204` sem corpo; a consulta posterior respondeu `404`. |
| Excluir um ID inexistente e listar os chamados | A exclusão respondeu `404`; após excluir o registro existente, a listagem respondeu `200` com `[]`. |

## Documentação

A Swagger UI e a especificação OpenAPI podem ser verificadas com o servidor em execução:

- Swagger UI: <http://127.0.0.1:5000/apidocs/>
- Especificação JSON: <http://127.0.0.1:5000/apispec_1.json>
