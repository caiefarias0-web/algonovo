# Backend

O backend foi confirmado no código: é **Python 3 com FastAPI**, servido por **Uvicorn**. As dependências estão em `backend/requirements.txt` e a configuração do entrypoint em `pyproject.toml`.

## `main.py`

- Cria a aplicação FastAPI com título e versão.
- Configura CORS com allowlist de origens locais, `allow_credentials=False`, métodos `GET` e `POST` e apenas o header `Content-Type`.
- Aplica headers de segurança em todas as respostas: CSP (com `frame-ancestors 'none'`), `X-Content-Type-Options`, `Referrer-Policy` e `Permissions-Policy`.
- Transforma exceções não previstas em `500` com mensagem genérica.
- Serve `/`, `/sobre.html`, `/robots.txt` e `/sitemap.xml`.
- Monta `/css`, `/js` e `/assets` como arquivos estáticos.

## Rotas

As rotas estão em `routes/api.py` e são documentadas em [api.md](api.md).

## Separação de responsabilidades

As rotas chamam funções de `services/mensagens.py`, que contêm a lógica de montagem de saudações e respostas. Assim, a rota só cuida da comunicação HTTP.

## Validação

`MensagemEntrada` usa Pydantic com limites de tamanho. Campos inválidos geram resposta `422` automática.
