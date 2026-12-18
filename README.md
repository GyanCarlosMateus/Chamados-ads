API de Chamados de Suporte (SQLite + Flask + Flasgger)

API REST em Python com Flask e persistência em SQLite para gerenciamento de chamados de suporte, documentada com Flasgger (Swagger 2.0).

Requisitos e Instalação

Python 3.11+

uv instalado

Clone o repositório e instale as dependências do projeto:

uv sync

Inicialização do Banco de Dados

O schema do banco está definido em schema.sql e o arquivo local do banco é criado em instance/chamados.db (pasta ignorada pelo Git via .gitignore). Para criar ou garantir a tabela sem apagar registros já existentes:

uv run flask --app app init-db

Execução da API

Inicie o servidor Flask:

uv run flask --app app run --host=0.0.0.0 --port=5000

Documentação Interativa (Swagger UI)

Com a API em execução, acesse:

Swagger UI: http://localhost:5000/apidocs/ (ou a URL encaminhada na porta 5000 no GitHub Codespaces com /apidocs/ no final)

Especificação JSON: http://localhost:5000/apispec_1.json

Endpoints Disponíveis

Método

Rota

Descrição

GET

/

Verifica se a API está em funcionamento (200).

POST

/chamados

Cadastra um novo chamado no SQLite com status inicial "aberto" (201).

GET

/chamados

Lista todos os chamados cadastrados (200). Retorna [] se não houver registros.

GET

/chamados/<id>

Consulta um chamado por ID (200 ou 404).

PUT

/chamados/<id>

Atualiza título, descrição, solicitante, prioridade e status, preservando o ID (200 ou 404).

DELETE

/chamados/<id>

Exclui o chamado do banco (204 sem corpo ou 404).

Exemplos de JSON

Cadastro (POST /chamados)

{
  "titulo": "Computador com adware",
  "descricao": "computador com virus.",
  "solicitante": "Luis",
  "prioridade": "alta"
}

Atualização (PUT /chamados/<id>)

{
  "titulo": "Computador com adware - Limpeza concluída",
  "descricao": "computador com virus removido após análise.",
  "solicitante": "Luis",
  "prioridade": "alta",
  "status": "resolvido"
}
