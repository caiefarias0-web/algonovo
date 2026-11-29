# Estrutura do projeto

## Raiz

| Arquivo | Função |
| --- | --- |
| `README.md` | Apresentação, instalação, execução e estrutura. |
| `.env.example` | Modelo de variáveis de ambiente (sem valores secretos). |
| `.gitignore` | Exclui `.venv`, `__pycache__`, `.env`, logs e arquivos do sistema. |

## `backend/`

| Arquivo | Função |
| --- | --- |
| `main.py` | Cria a aplicação FastAPI, configura CORS, registra rotas e serve o frontend. |
| `routes/api.py` | Define os endpoints da API. |
| `services/mensagens.py` | Funções de lógica de negócio separadas das rotas. |
| `requirements.txt` | Dependências Python (FastAPI e Uvicorn). |
| `__init__.py` | Marca os diretórios como pacotes Python. |

## `frontend/`

| Arquivo | Função |
| --- | --- |
| `index.html` | Página inicial com o planeta animado. |
| `sobre.html` | Página de apresentação pessoal. |
| `css/style.css` | Cores, tipografia, layout, animações e responsividade. |
| `js/script.js` | Movimento dos olhos, inclinação do planeta e chamada à API. |
| `assets/` | Imagens da Terra, floresta e foto pessoal. |

## `docs/`

Documentação técnica: estrutura, backend, frontend, aprendizado e segurança.

## Fluxo de uma requisição

1. O navegador abre `/` e `main.py` devolve `frontend/index.html`.
2. O HTML carrega `/css/style.css` e `/js/script.js` via `StaticFiles`.
3. O JavaScript chama `/api/status`; `routes/api.py` responde com JSON.
4. A resposta é exibida na página.

O mesmo servidor Uvicorn entrega o frontend e a API, dispensando múltiplos terminais.
