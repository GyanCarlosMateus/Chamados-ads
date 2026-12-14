API de Chamados de Suporte

Estudante

Gyan Carlos Mateus de Oliveira

Objetivo do Projeto

API REST desenvolvida em Python com Flask e gerenciada com uv para cadastro, listagem, consulta, atualização e exclusão de chamados de suporte em memória, com documentação interativa gerada pelo Flasgger (Swagger 2.0).

Instalação das Dependências

Com o uv instalado e o repositório clonado, instale as dependências do projeto com:

uv sync --locked

Execução da Aplicação

Para iniciar o servidor localmente ou no GitHub Codespaces, execute:

uv run flask --app app run --host=0.0.0.0 --port=5000

Documentação Interativa (Swagger / Flasgger)

Swagger UI: /apidocs/ (ex.: http://localhost:5000/apidocs/)

Especificação Swagger 2.0 (JSON): /apispec_1.json (ex.: http://localhost:5000/apispec_1.json)

Endpoints Disponíveis

GET / — Verifica se a API está em funcionamento (200).

POST /chamados — Cadastra um novo chamado em memória com id incremental e status inicial "aberto" (201).

GET /chamados — Lista todos os chamados cadastrados ou retorna [] quando não houver registros (200).

GET /chamados/{id} — Consulta um chamado específico pelo seu identificador (200 ou 404).

PUT /chamados/{id} — Atualiza os campos titulo, descricao, solicitante, status e prioridade preservando o id (200 ou 404).

DELETE /chamados/{id} — Remove o chamado correspondente pelo identificador (204 sem corpo ou 404).

Exemplo de Cadastro (POST /chamados)

curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'