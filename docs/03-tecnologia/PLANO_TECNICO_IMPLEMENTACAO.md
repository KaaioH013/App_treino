# Plano técnico de implementação

## Stack e arquitetura

Web responsiva Next.js + TypeScript; API Python/FastAPI; PostgreSQL; IndexedDB local; sincronização versionada/idempotente. PWA é uma possibilidade; apps Android/iOS futuros consomem a API.

```text
Navegador/PWA: UI + domínio + IndexedDB/outbox
                     │ HTTPS / JSON versionado
                     ▼
FastAPI: autenticação, autorização e serviços de domínio
                     │ transações
                     ▼
PostgreSQL

Mídia versionada em storage/CDN com cache, licença e metadados
```

Separar UI, domínio, casos de uso e adaptadores. FastAPI valida contratos em `/api/v1`; domínio independente de HTTP; banco com migrações; OpenAPI como contrato. Three.js/GLTFLoader para GLB sob demanda, com controles e alternativa sem WebGL.

## Domínio e dados

Separar usuários/perfis; exercícios, músculos, equipamentos, mídia, fontes e revisão; planos, dias, blocos, exercícios e prescrições/técnicas; sessões, exercícios executados, séries, notas e descanso; dispositivos, operações e conflitos; permissões e relações de treinadores. Valores executados e prescritos são distintos. IDs estáveis, timestamps UTC, dispositivo e versão. Carga, reps, unidades, RIR/RPE, descanso, técnica e nota são tipados. Definir retenção/exclusão antes de produção.

## API proposta

- `POST /api/v1/sync/push`: lote idempotente, aceite, rejeição validada e conflitos.
- `GET /api/v1/sync/pull?cursor=...`: mudanças e cursor novo.
- `GET/POST /api/v1/workout-plans` e edição versionada.
- `POST /api/v1/workout-sessions`, retomada, leitura e conclusão.
- `GET /api/v1/exercises` com busca/filtros; `GET /api/v1/exercises/{id}` com mídia/fontes.
- Perfil, histórico, métricas, conteúdo e exportação após definir escopo/permissão.

Cada comando recebe `operation_id`; servidor registra replay, valida `base_version` e não converte conflito em sucesso silencioso.

## Protocolo offline

1. Escrever sessão/série em IndexedDB numa transação local e atualizar a interface após confirmação.
2. Adicionar outbox com ID idempotente, entidade, versão base, dispositivo, timestamp original e payload.
3. Enviar lotes online com backoff/jitter.
4. API confirma/rejeita/registra conflito; pull por cursor atualiza o cache.
5. Sinalizar estado e resolver sem apagar séries executadas; correção preserva trilha.

Testar limite/ordem/dependência de lotes, clock skew, troca de dispositivo, migração local e encerramento de conta.

## Segurança, mídia e qualidade

Sessão segura (cookie `HttpOnly`, `Secure`, `SameSite` ou tokens rotativos após decisão); validar proprietário em cada operação; segredos fora do Git; limites de entrada; logs minimizados; backups/restauração; LGPD revisada. GLB versionado com origem/licença, dimensões, animações, materiais, tamanho, hash e revisão; carregamento sob demanda. Falha de WebGL mantém instruções textuais. Testar toque, teclado, redução de movimento, memória e rede móvel.

Frontend: lint, typecheck, unitários, componentes, sync e E2E. API: unitários, integração PostgreSQL e contrato OpenAPI. CI com builds repetíveis, dependências fixadas e análise de vulnerabilidade/licença. Testar offline, replay, conflito, migração, backup, autorização, exportação e exclusão; não declarar compatibilidade móvel antes de testar aparelhos reais.

## Sequência integrada

1. Revisar design doc e resolver autenticação, unidades, perfil mínimo, primeira entrega utilizável e retenção.
2. Fundação do monorepo, lint/typecheck, API health, migrações, contrato OpenAPI, CI e ambientes.
3. Conta e catálogo versionado; busca/detalhe com fonte/licença.
4. Planejamento: editor, sessões/dias/blocos, técnicas, prescrições e modelos.
5. Execução offline, registro rápido, retomada, conclusão e outbox.
6. Push/pull, idempotência, conflitos, histórico, exportação e restauração.
7. Biblioteca visual, educação, acessibilidade e desempenho.
8. Sugestões/monitoramento após definir evidência e limites.
9. Módulo treinador: consentimento, permissões, programas e histórico.
10. Produção: segurança, observabilidade, backup, teste em aparelhos e revisão profissional/editorial/legal.

## Portões de entrega

Série offline sobrevive a recarga; replay não duplica; conflito não apaga execução; mudança de plano mostra versão; mídia/conteúdo retêm fonte/licença/revisão; fluxo atende toque/teclado/acessibilidade; compatibilidade só é declarada depois de teste real.

## Bloqueios ainda sem decisão

Autenticação, hospedagem, orçamento, usuários/dispositivos de teste, dados opcionais, retenção, propósito das sugestões, responsável técnico/editorial, publicação e biomecânica. Registrar decisões em `DECISOES_E_CONTEXTO.md` antes de implementar comportamentos dependentes.
