# API

A API roda em Python com FastAPI. Todas as rotas são documentadas automaticamente em `/docs`.

## `GET /api/status`

Endpoint usado pelo botão "Testar API" da página inicial. Não recebe parâmetros nem credenciais.

Resposta `200 OK`:

```json
{
  "status": "ok",
  "mensagem": "Backend funcionando"
}
```

O frontend verifica `resposta.ok`, converte o corpo com `resposta.json()` e valida os campos `status` e `mensagem` antes de exibir o resultado. Se a resposta não for JSON ou o status HTTP for diferente de 2xx, a interface mostra uma mensagem genérica de erro, sem detalhes internos.

## `GET /api/saudacao/{nome}`

Recebe o nome pela URL. Exemplo: `/api/saudacao/Ana`.

Resposta `200`:

```json
{ "saudacao": "Olá, Ana! Bem-vindo ao Algo Novo." }
```

## `POST /api/mensagem`

Corpo esperado (validado com Pydantic):

```json
{ "nome": "Ana", "texto": "Olá!" }
```

`nome` aceita de 1 a 80 caracteres e `texto` de 1 a 500. Campos vazios geram erro de validação.

Resposta `200`:

```json
{ "recebido": true, "resposta": "Ana disse: Olá!" }
```

## Erros

Erros de validação retornam `422` com detalhes do campo. Erros internos são transformados pelo middleware em `500` com a mensagem genérica `{"detail": "Erro interno do servidor."}`, sem expor exceções.
