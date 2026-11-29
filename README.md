# Algo Novo

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)

**Demonstração:** https://algonovo-caue-d209.vercel.app/

## Capturas de tela

Página inicial — o planeta com os olhos que acompanham o cursor:

![Página inicial do Algo Novo](screenshots/home.jpeg)

Página Sobre — apresentação e processo de desenvolvimento:

![Página Sobre do Algo Novo](screenshots/sobre.jpeg)

## Sobre o projeto

Criei o Algo Novo para aprender desenvolvimento web na prática. A ideia era simples: um planeta Terra que gira sozinho e cujos olhos acompanham o cursor. Não havia um problema de mercado para resolver — eu queria entender como uma ideia visual vira código e como o navegador conversa com um servidor.

Usei HTML para a estrutura, CSS para desenhar e animar o planeta, JavaScript para a interação com o mouse e Python com FastAPI para servir as páginas e responder a um endpoint de teste. A inteligência artificial me ajudou como apoio, explicando conceitos e apontando caminhos, mas as decisões de layout, as cores e o conceito do planeta foram meus. Escrevi o código no VS Code, testei, errei e corrigi várias vezes até chegar nessa versão.

## Funcionalidades

- Planeta em CSS com a imagem da Terra (NASA, domínio público) girando continuamente.
- Olhos com parte branca fixa e pupila que segue o cursor, com limite de movimento.
- Botão que consulta a API e mostra o resultado na página, com estados de carregamento e erro.
- Página Sobre com minha apresentação, o que aprendi e as dificuldades que encontrei.
- Layout responsivo, navegação por teclado e respeito a `prefers-reduced-motion`.
- Cabeçalhos de segurança, CORS restrito e documentação do projeto.

## Tecnologias

| Camada | Tecnologia |
| --- | --- |
| Backend | Python 3, FastAPI, Uvicorn, Pydantic |
| Frontend | HTML5, CSS3, JavaScript puro (sem framework) |
| Imagens | Terra (NASA, domínio público), floresta (Unsplash/Pexels) |
| Deploy | Vercel |
| Versionamento | Git e GitHub |

## Estrutura

```text
.
├── backend/
│   ├── main.py                 # App FastAPI, CORS, headers e arquivos estáticos
│   ├── routes/api.py           # Endpoints /api/status, /api/saudacao, /api/mensagem
│   └── services/mensagens.py   # Lógica de negócio
├── frontend/
│   ├── index.html              # Página inicial (planeta + explicações)
│   ├── sobre.html              # Página sobre mim e o projeto
│   ├── css/style.css           # Estilos, animação e responsividade
│   ├── js/script.js            # Olhos, inclinação e chamada à API
│   └── assets/                 # Imagens (Terra, floresta, foto)
├── docs/                       # Documentação técnica
├── pyproject.toml              # Configuração do projeto e entrypoint FastAPI
├── requirements.txt            # (em backend/) dependências Python
└── README.md
```

## Como executar

```bash
git clone https://github.com/caiefarias0-web/algonovo.git
cd algonovo
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```

Abra http://127.0.0.1:8000/. A documentação automática da API fica em http://127.0.0.1:8000/docs.

## API

### `GET /api/status`

Endpoint de teste. Não recebe parâmetros.

Resposta `200`:
```json
{ "status": "ok", "mensagem": "Backend funcionando" }
```

### Outras rotas

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/api/saudacao/{nome}` | Devolve uma saudação com o nome informado. |
| POST | `/api/mensagem` | Recebe `{"nome": "...", "texto": "..."}` e confirma o recebimento. |

## O que aprendi

Aprendi a separar rotas da lógica no backend, a usar variáveis CSS e Flexbox, a ouvir eventos do mouse e a tratar carregamento e erro numa requisição `fetch`. Também entendi na prática por que CORS, cabeçalhos de segurança e acessibilidade importam, mesmo num projeto pequeno.

A dificuldade que mais me tomou tempo foi o olho: em uma tentativa, a pupila girava junto com a Terra e aparecia uma mancha preta duplicada. Reorganizei o HTML em camadas, separei o branco da pupila e limitei o deslocamento para a pupila não sair do olho.

## Documentação

- [Estrutura](docs/estrutura.md)
- [Backend](docs/backend.md)
- [Frontend](docs/frontend.md)
- [API](docs/api.md)
- [Segurança](docs/SECURITY.md)
- [Aprendizado](docs/aprendizado.md)

## Segurança

Não uso credenciais, chaves ou variáveis secretas. O CORS aceita apenas origens locais, sem credenciais, e os headers incluem CSP com `frame-ancestors 'none'`, `X-Content-Type-Options`, `Referrer-Policy` e `Permissions-Policy`. Detalhes em [docs/SECURITY.md](docs/SECURITY.md).

## Licença

Não adicionei licença de código aberto. As imagens de terceiros mantêm suas licenças originais (NASA e Unsplash/Pexels).
