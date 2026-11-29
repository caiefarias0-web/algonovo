# Segurança

Data da revisão: 2026-11-29

## Resultado

Nenhuma credencial real foi encontrada no projeto.

| Verificação | Resultado |
| --- | --- |
| Chaves de API, tokens, senhas | Nenhuma |
| Arquivos `.env` versionados | Nenhum (apenas `.env.example`, sem valores) |
| Chaves privadas / certificados | Nenhum |
| Arquivos sensíveis no Git | Nenhum |
| Links externos | `target="_blank"` com `rel="noopener noreferrer"` |
| Dados enviados a terceiros | Nenhum |

## Observações

- O projeto não usa autenticação, banco de dados nem APIs pagas.
- O CORS do backend libera apenas origens locais; em produção deve ser restrito ao domínio real.
- Imagens de terceiros: Terra (NASA, domínio público) e floresta (Unsplash/Pexels, licenças livres).

## Se uma credencial aparecer no futuro

1. Revogar a credencial na origem.
2. Armazenar a substituta em variáveis de ambiente, nunca no código.
3. Remover do histórico do Git e avisar o responsável.
