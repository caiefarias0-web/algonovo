# Frontend

O frontend é composto por HTML semântico, CSS e JavaScript puro, servidos pelo mesmo Uvicorn do backend.

## Páginas

- `index.html` — página inicial com o planeta animado, menu, seção de contato e botão de teste da API.
- `sobre.html` — apresentação pessoal, com foto e texto, sobre fundo de floresta.

## `style.css`

- Variáveis de cor em `:root` (`--fundo`, `--texto`, `--destaque`).
- Layout com Flexbox e espaçamentos em `rem`.
- `.planeta` com `border-radius: 50%`, brilho e `transition` para inclinação suave.
- `.terra` com `animation: girarTerra 40s linear infinite` (rotação do globo).
- `.olho` com brilho branco; os olhos se deslocam com `transform` via JavaScript.
- `@media (max-width: 600px)` reduz o planeta e ajusta tipografia em telas pequenas.

## `script.js`

- Seleciona planeta e olhos com `document.querySelector`.
- Escuta `mousemove` em `document`.
- Calcula a diferença entre o cursor e o centro do planeta com `getBoundingClientRect()`.
- Move os olhos com `translate` (limitado a 16px) e inclina o planeta com `rotateX`/`rotateY`.
- No clique do botão, usa `fetch("/api/status")` com `async/await` e escreve a resposta em `#resultado-api` via `textContent`.

## Convenções de seletores

| HTML | JavaScript |
| --- | --- |
| `id="resultado-api"` | `querySelector("#resultado-api")` |
| `class="olho"` | `querySelector(".olho")` |

IDs não podem conter espaços; use hífen para separar palavras.
