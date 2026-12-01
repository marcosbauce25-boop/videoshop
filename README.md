# Videoloja

Protótipo móvel (PWA) para testar a identificação de links de produtos de Shopee, Mercado Livre e Amazon.

## Estado atual
- Interface web instalável no Android quando publicada em HTTPS.
- Identificação básica do marketplace pelo endereço colado.
- Backend FastAPI de demonstração com endpoint `/v1/products/resolve`.
- **Ainda não gera vídeos**, não cria links afiliados automaticamente e não consulta APIs privadas.
- Shopee e Amazon exigem integrações oficiais e credenciais. A consulta do Mercado Livre depende das regras e disponibilidade da API pública.

## Executar localmente
Veja `backend/README.md` para iniciar a API. Para publicar, será necessário configurar um serviço de hospedagem e HTTPS.

## Segurança
Nunca coloque senhas, tokens ou chaves de API no repositório público.
