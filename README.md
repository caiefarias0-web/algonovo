# Algo Novo

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)

Projeto de estudo e portfólio que combina um **backend em Python (FastAPI)** com um **frontend feito à mão em HTML, CSS e JavaScript puro**. O destaque visual é um planeta Terra que gira continuamente e acompanha o cursor com seus olhos.

> **Demonstração:** https://algonovo-c07xj6nq3-caue-d209.vercel.app/

---

## Sobre o projeto

O Algo Novo nasceu como uma experiência de aprendizado: construir uma aplicação web completa do zero, entendendo na prática como o navegador conversa com um servidor Python. Não é uma ferramenta de mercado — é um projeto para explorar, testar e evoluir.

A proposta une três camadas:

- **Backend:** API em FastAPI com endpoints de teste e validação de dados.
- **Frontend:** página estática com animação CSS, interação em JavaScript e comunicação com a API via `fetch`.
- **Documentação:** arquivos que explicam a estrutura, o backend, o frontend e o caminho percorrido.

## Funcionalidades

- Planeta Terra animado em CSS, com rotação contínua e inclinação suave conforme o mouse.
- Olhos que acompanham o movimento do cursor.
- Botão de teste que consulta a API Python e exibe a resposta na página.
- Página **Sobre** com apresentação pessoal e fundo de floresta.
- Link de contato via LinkedIn.
- Layout responsivo para celulares.
- Tratamento básico de erros na API e validação de dados com Pydantic.

## Tecnologias

| Camada | Tecnologia |
| --- | --- |
| Backend | Python 3, FastAPI, Uvicorn, Pydantic |
| Frontend | HTML5, CSS3, JavaScript (ES6+) |
| Servidor local | Uvicorn com `--reload` |
| Imagens | NASA (Terra, domínio público) e Unsplash/Pexels (floresta) |
| Versionamento | Git e GitHub |
| Deploy | Vercel |

## Estrutura

```text
Algo Novo/
├── backend/
│   ├── main.py              # Aplicação FastAPI, CORS e arquivos estáticos
│   ├── routes/api.py        # Endpoints /api/status, /api/saudacao, /api/mensagem
│   ├── services/mensagens.py# Lógica de negócio
│   └── requirements.txt     # Dependências Python
├── frontend/
│   ├── index.html           # Página inicial com o planeta
│   ├── sobre.html           # Página de apresentação
│   ├── css/style.css        # Estilos e animações
│   ├── js/script.js         # Interações e comunicação com a API
│   └── assets/              # Imagens (Terra, floresta, foto)
├── docs/                    # Documentação técnica
├── .env.example             # Modelo de variáveis de ambiente
└── .gitignore
```

## Instalação

```bash
git clone https://github.com/caiefarias0-web/algonovo.git
cd algonovo
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

## Execução

```bash
uvicorn backend.main:app --reload --port 8000
```

Acesse:

- Site: http://127.0.0.1:8000/
- Página Sobre: http://127.0.0.1:8000/sobre.html
- API: http://127.0.0.1:8000/api/status
- Documentação automática: http://127.0.0.1:8000/docs

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/` | Página inicial |
| GET | `/sobre.html` | Página Sobre |
| GET | `/api/status` | Teste de funcionamento do backend |
| GET | `/api/saudacao/{nome}` | Saudação personalizada |
| POST | `/api/mensagem` | Recebe `nome` e `texto` em JSON e responde |

## Documentação

- [Estrutura](docs/estrutura.md)
- [Backend](docs/backend.md)
- [Frontend](docs/frontend.md)
- [Aprendizado](docs/aprendizado.md)
- [Segurança](docs/SECURITY.md)

## Segurança

O projeto não usa credenciais, chaves de API ou variáveis secretas. Nenhum `.env` real é versionado. Links externos usam `rel="noopener noreferrer"`. Detalhes em [docs/SECURITY.md](docs/SECURITY.md).

## Licença

Sem licença de código aberto definida. Imagens de terceiros mantêm suas licenças originais (domínio público/NASA e Unsplash/Pexels).
