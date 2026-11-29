# Frontend

HTML, CSS e JavaScript puro, servidos pelo mesmo Uvicorn do backend.

## Páginas

- `index.html` — planeta, textos sobre o projeto, botão de teste da API e links para GitHub/demonstração.
- `sobre.html` — foto, texto autoral, o que eu queria aprender, dificuldades e o que ficou pronto.

## Estilos

- Variáveis de cor em `:root` e Tipografia com `clamp()` para escalar entre celular e desktop.
- `.planeta` usa `aspect-ratio: 1` e `width: min(520px, 90vw)`.
- `.terra` gira com `animation: girarTerra 40s linear infinite`.
- `.olho` é branco e fixo; `.pupila` é preta e se desloca com `transform`.
- `:focus-visible` dá contorno visível em links e botões.
- `@media (prefers-reduced-motion: reduce)` desliga a rotação e as transições.
- `@media (max-width: 600px)` ajusta tamanhos e espaçamentos.

## JavaScript

- Seleciona planeta e pupilas com `querySelector`.
- Em `mousemove`, calcula a diferença entre o cursor e o centro do planeta com `getBoundingClientRect()` e limita o movimento das pupilas a 12 px.
- Não registra o movimento do mouse quando `prefers-reduced-motion` está ativo.
- No clique do botão: desabilita o botão, mostra "Consultando…", faz `fetch` de `/api/status`, valida `resposta.ok`, converte o JSON e confere os campos. Em qualquer falha, mostra mensagem genérica. Reabilita o botão no `finally`.

## SEO e compartilhamento

As duas páginas têm `meta description`, `canonical`, Open Graph e Twitter Cards. A página inicial também tem JSON-LD do tipo `CreativeWork`. `robots.txt` permite indexação e `sitemap.xml` lista as duas páginas.
