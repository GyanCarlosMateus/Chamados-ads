TESTES.md

Registro de Testes Manuais — Swagger UI

Testes executados manualmente pela interface Swagger UI (/apidocs/), utilizando a especificação Swagger 2.0 (/apispec_1.json) com o servidor Flask recém-iniciado e armazenamento em memória.

Passo 1 — Listar sem registros

Operação executada: GET /chamados

Resultado esperado: Status HTTP 200 e array JSON vazio ([]).

Status e resultado observados: Status HTTP 200 e corpo [].

Situação: Sucesso

Passo 2 — Cadastrar dois chamados diferentes

Operação executada: POST /chamados (duas requisições distintas)

JSON enviado (Chamado 1):

{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}

JSON enviado (Chamado 2):

{
  "titulo": "Computador não liga",
  "descricao": "A máquina da recepção não dá sinal de energia.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}

Resultado esperado: Status HTTP 201 em ambos os cadastros, com identificadores (id) distintos e status inicial definido como "aberto".

Status e resultado observados:

Primeiro cadastro: Status HTTP 201, retornado com "id": 1 e "status": "aberto".

Segundo cadastro: Status HTTP 201, retornado com "id": 2 e "status": "aberto".

Situação: Sucesso

Passo 3 — Listar os chamados

Operação executada: GET /chamados

Resultado esperado: Status HTTP 200 contendo um array JSON com os dois chamados cadastrados.

Status e resultado observados: Status HTTP 200, retornando o array com os registros de id: 1 e id: 2.

Situação: Sucesso

Passo 4 — Consultar cada chamado pelo ID

Operação executada: GET /chamados/1 e GET /chamados/2

Resultado esperado: Status HTTP 200 e os dados correspondentes a cada identificador consultado.

Status e resultado observados:

GET /chamados/1: Status HTTP 200 com os dados completos do chamado de id: 1 (solicitante Ana).

GET /chamados/2: Status HTTP 200 com os dados completos do chamado de id: 2 (solicitante Carlos).

Situação: Sucesso

Passo 5 — Atualizar o primeiro chamado

Operação executada: PUT /chamados/1

JSON enviado:

{
  "titulo": "Impressora sem conexão - Resolvido",
  "descricao": "A impressora voltou a responder após reiniciar o switch.",
  "solicitante": "Ana",
  "status": "resolvido",
  "prioridade": "media"
}

Resultado esperado: Status HTTP 200, preservação do mesmo id (1) e retorno do chamado com os campos atualizados.

Status e resultado observados: Status HTTP 200, mantendo "id": 1 e refletindo os novos valores de titulo, descricao e status ("resolvido").

Situação: Sucesso

Passo 6 — Consultar os dois chamados novamente

Operação executada: GET /chamados/1 e GET /chamados/2

Resultado esperado: Status HTTP 200 em ambas as consultas, com o primeiro chamado atualizado e o segundo preservado sem alterações.

Status e resultado observados:

GET /chamados/1: Status HTTP 200 exibindo os dados atualizados no Passo 5.

GET /chamados/2: Status HTTP 200 exibindo os dados originais intactos.

Situação: Sucesso

Passo 7 — Excluir o primeiro chamado

Operação executada: DELETE /chamados/1

Resultado esperado: Status HTTP 204, sem corpo na resposta.

Status e resultado observados: Status HTTP 204 e corpo de resposta vazio.

Situação: Sucesso

Passo 8 — Consultar o chamado excluído

Operação executada: GET /chamados/1

Resultado esperado: Status HTTP 404 e mensagem JSON informando que o chamado não foi encontrado.

Status e resultado observados: Status HTTP 404 e corpo {"mensagem": "Chamado não encontrado"}.

Situação: Sucesso

Passo 9 — Listar novamente

Operação executada: GET /chamados

Resultado esperado: Status HTTP 200 retornando um array contendo apenas o segundo chamado (id: 2).

Status e resultado observados: Status HTTP 200 retornando somente o registro de id: 2.

Situação: Sucesso

Passo 10 — Atualizar e excluir um ID inexistente

Operação executada: PUT /chamados/9999 e DELETE /chamados/9999

JSON enviado no PUT:

{
  "titulo": "Chamado inexistente",
  "descricao": "Teste de atualização para ID que não existe.",
  "solicitante": "Teste",
  "status": "aberto",
  "prioridade": "baixa"
}

Resultado esperado: Status HTTP 404 em ambas as operações, sem criar novos registros nem alterar os existentes.

Status e resultado observados:

PUT /chamados/9999: Status HTTP 404 e corpo {"mensagem": "Chamado não encontrado"}.

DELETE /chamados/9999: Status HTTP 404 e corpo {"mensagem": "Chamado não encontrado"}.

Situação: Sucesso