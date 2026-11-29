# Segurança

Revisão realizada em 29/11/2026 e atualizada nesta revisão.

## Credenciais

Nenhuma chave de API, token, senha ou arquivo `.env` real foi encontrado no código ou no histórico do Git. O repositório contém apenas `.env.example`, sem valores. O `.gitignore` cobre `.env`, `.pem`, `.key` e ambientes virtuais.

## Headers de resposta

O middleware em `backend/main.py` aplica a todas as respostas:

- `Content-Security-Policy`: apenas recursos do próprio domínio; `frame-ancestors 'none'` evita clickjacking; `object-src 'none'`; `upgrade-insecure-requests`.
- `X-Content-Type-Options: nosniff`.
- `Referrer-Policy: strict-origin-when-cross-origin`.
- `Permissions-Policy`: desativa câmera, microfone, geolocalização e pagamento.

O `style-src` inclui `'unsafe-inline'` porque a página usa um bloco `<script type="application/ld+json">` e estilos inline mínimos; nenhum script externo é carregado. Se esse bloco for removido no futuro, o `'unsafe-inline'` pode ser retirado.

## CORS

`allow_origins` contém apenas `127.0.0.1:8000`, `localhost:8000` e `localhost:5500`. `allow_credentials` é `False` porque o projeto não usa cookies nem autenticação. `allow_methods` está limitado a `GET` e `POST`, e `allow_headers` apenas a `Content-Type`.

## Frontend

- Sem `console.log` ou comentários de depuração na versão publicada.
- Erros de rede, HTTP e JSON são tratados com mensagem genérica na interface.
- Links externos usam `rel="noopener noreferrer"`.
- O brilho do olho e a inclinação do planeta respeitam `prefers-reduced-motion`.

## API

- Exceções não tratadas viram `500` com mensagem genérica, sem detalhes internos.
- Validação de tamanho de campos com Pydantic em `/api/mensagem`.

## Imagens

Terra: NASA, domínio público. Floresta: Unsplash/Pexels, licenças livres. Foto pessoal: autoral.
