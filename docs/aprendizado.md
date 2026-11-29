# Caminho de aprendizado

## Etapas percorridas

| Etapa | O que aconteceu |
| --- | --- |
| Ambiente | Criei um ambiente virtual e instalei FastAPI e Uvicorn. |
| Estrutura | Separei `backend/`, `frontend/` e `docs/`. |
| Backend | Escrevi rotas, services e validação com Pydantic. |
| Teste da API | Testei os endpoints em `/docs` e com requisições diretas. |
| HTML | Montei cabeçalho, navegação, seções e página Sobre. |
| CSS | Defini cores, tipografia, planeta, olhos e responsividade. |
| JavaScript | Fiz os olhos seguirem o mouse e o botão consultar a API. |
| Integração | Exibi a resposta da API na página. |
| Revisão | Corrigi CORS, headers de segurança, acessibilidade, SEO e documentação. |
| Publicação | Repositório no GitHub e deploy na Vercel. |

## Dificuldades

A maior dificuldade foi o olho. Houve uma versão em que a pupila girava junto com a Terra e aparecia uma segunda mancha preta. Reorganizei o HTML em camadas: a imagem da Terra em `.terra`, o branco do olho em `.olho` e a pupila em `.pupila`. Também limitei o deslocamento para a pupila não sair do olho.

No celular, os olhos ficaram grandes demais. Ajustei o tamanho e a distância entre eles dentro de um `@media`.

Na integração, o botão primeiramente não tratava erros. Agora ele mostra carregamento, sucesso ou falha sem expor detalhes internos.

## O que aprendi

- Separar rotas e lógica de negócio no backend.
- Usar variáveis CSS, Flexbox e `clamp()` para tipografia responsiva.
- Ouvir eventos do mouse e calcular posições com `getBoundingClientRect()`.
- Tratar `fetch` com estados de carregamento e erro.
- Aplicar CORS restrito, headers de segurança e `prefers-reduced-motion`.
- Escrever README e documentação que explicam o processo, não só o resultado.

## Próximos passos

- Escrever testes automatizados com pytest.
- Adicionar um formulário de contato com validação no backend.
- Melhorar ainda mais a navegação por teclado.
