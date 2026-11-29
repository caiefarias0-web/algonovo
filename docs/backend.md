# Backend

O backend roda em Python com **FastAPI**. Ele recebe requisições HTTP do navegador, processa e devolve respostas em JSON.

## `main.py`

- Cria `app = FastAPI(...)` com título e versão.
- Configura `CORSMiddleware` para permitir chamadas do frontend local.
- Registra o router definido em `routes/api.py`.
- Serve `index.html` em `/` e `sobre.html` em `/sobre.html`.
- Monta `css`, `js` e `assets` como arquivos estáticos.

## `routes/api.py`

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/api/status` | Retorna `{"status": "ok", "mensagem": "Backend funcionando"}`. |
| GET | `/api/saudacao/{nome}` | Recebe `nome` pela URL e devolve uma saudação. |
| POST | `/api/mensagem` | Recebe `{"nome": ..., "texto": ...}` e responde confirmando. |

O prefixo `/api` é definido no `APIRouter`, evitando repetição.

## Validação

`MensagemEntrada` usa **Pydantic**. Se o JSON estiver incompleto ou com tipos errados, o FastAPI responde automaticamente com erro `422`.

## Erros

`HTTPException(status_code=400, detail="...")` produz respostas de erro com código HTTP e mensagem.

## Documentação automática

O FastAPI gera uma interface interativa em **/docs**, útil para testar os endpoints sem o frontend.
