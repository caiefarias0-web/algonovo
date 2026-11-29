# Estrutura do projeto

## Raiz

| Arquivo | Função |
| --- | --- |
| `README.md` | Apresentação em primeira pessoa, execução, API e aprendizados. |
| `pyproject.toml` | Nome do projeto e entrypoint FastAPI usado pela Vercel. |
| `.env.example` | Modelo de variáveis de ambiente (sem valores). |
| `.gitignore` | Exclui `.venv`, `__pycache__`, `.env`, chaves e arquivos do sistema. |
| `screenshots/` | Capturas da página inicial e da página Sobre. |

## `backend/`

| Arquivo | Função |
| --- | --- |
| `main.py` | App FastAPI, CORS restrito, headers de segurança, páginas e arquivos estáticos. |
| `routes/api.py` | Endpoints `/api/status`, `/api/saudacao/{nome}` e `/api/mensagem`. |
| `services/mensagens.py` | Funções de lógica de negócio separadas das rotas. |
| `requirements.txt` | FastAPI e Uvicorn. |

## `frontend/`

| Arquivo | Função |
| --- | --- |
| `index.html` | Página inicial: planeta, explicações, teste da API e links. |
| `sobre.html` | Página sobre mim, aprendizados e dificuldades. |
| `css/style.css` | Cores, tipografia, animação, responsividade e estados de foco. |
| `js/script.js` | Olhos que seguem o cursor e chamada à API com tratamento de estados. |
| `assets/` | Terra (NASA), floresta, foto pessoal e um README explicativo. |
| `robots.txt` e `sitemap.xml` | Arquivos para mecanismos de busca. |

## `docs/`

Documentação: estrutura, backend, frontend, API, segurança e aprendizado.

## Fluxo

O navegador carrega o HTML servido pelo Uvicorn; o CSS e o JS vêm de `/css` e `/js`. O botão de teste chama `/api/status` e recebe um JSON. O mesmo servidor entrega tudo, sem necessidade de outro terminal.
