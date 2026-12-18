Registro de Testes — API de Chamados (SQLite)

Registro dos testes executados manualmente via Swagger UI (/apidocs/) na API de chamados com persistência em SQLite (instance/chamados.db), incluindo reinicializações do servidor entre as etapas para comprovar a persistência dos dados e o isolamento entre registros.

Chamados cadastrados para os testes

Chamado 1 (id: 1 — Luis):

{
  "id": 1,
  "titulo": "Computador com adware",
  "descricao": "computador com virus.",
  "solicitante": "Luis",
  "prioridade": "alta",
  "status": "aberto"
}

Chamado 2 (id: 2 — Marcos):

{
  "id": 2,
  "titulo": "Computador com adware",
  "descricao": "computador com virus.",
  "solicitante": "Marcos",
  "prioridade": "media",
  "status": "aberto"
}

1. Cadastro e persistência após reiniciar a API

Operação: POST /chamados (cadastro do chamado do Luis, id: 1, e do chamado do Marcos, id: 2).

Verificação: Reinicialização do servidor Flask (Ctrl + C e uv run flask --app app run --host=0.0.0.0 --port=5000), seguida de consulta com GET /chamados e GET /chamados/1.

Resultado esperado: Status HTTP 201 em ambos os cadastros com status: "aberto" e IDs gerados pelo SQLite; após reiniciar a API, status HTTP 200 mantendo os dois chamados salvos.

Resultado obtido: Status HTTP 201 nos dois cadastros (id: 1 para Luis e id: 2 para Marcos) e status HTTP 200 após reiniciar a API, confirmando a persistência dos registros no SQLite.

Situação: Sucesso

2. Atualização persistida, isolamento e reinicialização

Operação: PUT /chamados/1

Corpo enviado:

{
  "titulo": "Computador com adware - Limpeza concluída",
  "descricao": "computador com virus removido após análise.",
  "solicitante": "Luis",
  "prioridade": "alta",
  "status": "resolvido"
}

Verificação: Reinicialização da API, seguida de GET /chamados/1, GET /chamados/2 e GET /chamados.

Resultado esperado: Status HTTP 200 preservando o id: 1, dados atualizados mantidos após reiniciar a API e o chamado id: 2 (Marcos) inalterado.

Resultado obtido: Status HTTP 200 no PUT /chamados/1 mantendo id: 1; após reiniciar a API, GET /chamados/1 retornou 200 com os dados atualizados e GET /chamados/2 retornou 200 com os dados originais de Marcos preservados.

Situação: Sucesso

3. Exclusão persistida e reinicialização

Operação: DELETE /chamados/1

Verificação: Reinicialização da API, seguida de GET /chamados/1 e GET /chamados.

Resultado esperado: Status HTTP 204 sem corpo na exclusão; após reiniciar a API, GET /chamados/1 retorna 404 com mensagem JSON de não encontrado e o chamado id: 2 (Marcos) permanece intacto.

Resultado obtido: Status HTTP 204 (sem corpo) na exclusão do id: 1; após reiniciar a API, GET /chamados/1 retornou 404 e GET /chamados retornou 200 contendo apenas o chamado id: 2 (Marcos).

Situação: Sucesso

4. Consulta, atualização e exclusão de IDs inexistentes

Operações: GET /chamados/999999, PUT /chamados/999999 (com JSON válido) e DELETE /chamados/999999.

Resultado esperado: Status HTTP 404 com mensagem JSON em todas as operações, sem criar novos registros nem alterar os existentes.

Resultado obtido: Status HTTP 404 com mensagem JSON ("Chamado não encontrado") em todas as três operações, sem afetar o chamado id: 2.

Situação: Sucesso