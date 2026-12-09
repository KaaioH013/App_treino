# Decisões e contexto consolidado

Data da consolidação: 08/12/2026.

## Decisões aprovadas

| Tema | Decisão | Situação |
|---|---|---|
| Público inicial | Praticantes individuais de musculação | Aprovado |
| Escopo | Treinamento abrangente, não limitado à hipertrofia | Aprovado |
| Produto | Completo no planejamento, do básico ao avançado | Aprovado |
| Entrega | Evitar MVP artificialmente capado e ciclos longos até algo utilizável; construir módulos integrados com testes contínuos | Aprovado |
| Plataforma inicial | Web responsiva para desktop e celular; PWA possível | Aprovado |
| Apps nativos | Android/iOS em etapa futura, consumindo a mesma API | Futuro |
| Stack | Next.js + TypeScript + Python FastAPI + PostgreSQL | Aprovado |
| Offline | IndexedDB no frontend e sincronização com backend | Direção aprovada |
| Criação de treino | Manual, modelos prontos e sugestão automática | Aprovado |
| Detalhe do treino | Séries tradicionais, bi-set, tri-set, drop-set, rest-pause, aquecimento, séries válidas, carga, reps, descanso, RIR/RPE e técnicas avançadas | Aprovado |
| Educação | Instruções, músculos, dicas, erros comuns, correções, variações e substituições | Aprovado |
| Ciência | Fisiologia, anatomia funcional, biomecânica, hipertrofia, força, resistência, condicionamento, periodização, volume, intensidade, frequência, proximidade da falha, recuperação, fadiga, mobilidade, nutrição relacionada ao treino e monitoramento | Escopo aprovado |
| Treinadores | Preparar arquitetura para futura relação treinador-aluno | Futuro |
| Uso inicial | Privado, usuário e amigos | Aprovado |
| Revisão pré-comercial | Convidar profissional de Educação Física conhecido para revisar metodologia e melhorias | Intenção aprovada; formato formal pendente |
| Dataset | Investigar hasaneyldrm/exercises-dataset | Candidato, não homologado |
| Gym Visual | Não iniciar negociação/licenciamento por custo e burocracia; não depender dessa mídia | Decisão atual |
| Visual | Buscar animação própria e/ou fontes alternativas; SVG/HTML como complemento | Direção |
| Referência visual | Mockup e GIF de supino aprovados em 08/12/2026 | Aprovado |
| Three.js procedural | Boneco geométrico simplificado reprovado | Reprovado |

## Histórico da biblioteca visual

1. O dataset hasaneyldrm/exercises-dataset foi analisado no README e schema, não houve auditoria completa dos 1.324 registros.
2. O repositório declara MIT para código/estrutura/dados/textos, mas as mídias atribuídas à Gym Visual têm restrições próprias. MIT não deve ser interpretada como licença das imagens/GIFs.
3. O usuário não quer depender de pedido de autorização ou licença paga da Gym Visual.
4. Foi criado mockup de tela para Supino Reto com Barra, com personagem anatômico realista, músculos destacados, instruções, dicas e erros comuns. A aparência foi aprovada.
5. Foi criado storyboard e GIF de supino com quadros gerados. O GIF foi aprovado como padrão estético, não como prova de correção biomecânica.
6. Foi criado protótipo HTML com Three.js. No visualizador interno do ChatGPT a área ficou vazia; no navegador externo do iPhone a cena WebGL renderizou.
7. O modelo procedural tinha anatomia ruim, proporções estranhas e aparência de brinquedo. O usuário reprovou o resultado.
8. Próxima investigação: modelo humano 3D realista, rigging e animação no Blender, exportação GLB/glTF e exibição no Three.js. Essa abordagem ainda precisa ser validada.

## Decisões em aberto

Nome/identidade, monetização, plano gratuito/pago, modalidades e objetivos da primeira versão utilizável, taxonomia final de exercícios, fonte definitiva de modelos/animações, variações de personagem, processo de revisão científica, modelo final de dados, responsabilidade técnica e parecer jurídico.

## Atualização de execução — 09/12/2026

- Blender 4.3.2 foi instalado e executado via CLI; render e GLB gerados.
- Modelo anatômico detalhado sob CC0 1.0 incluído e documentado em `assets/character/SOURCE_AND_LICENSES.md`.
- Rig próprio de 20 ossos, pesos normalizados, IK de mãos e cinco poses de supino exportados. Movimento é ilustrativo e ainda requer revisão profissional.
- Render, pesos/poses e estrutura GLB passaram em validações locais. Visualizador Three.js carrega o GLB real; falta validação em iPhone/Android físicos.
- Referências visuais aprovadas continuam registradas; os binários de mockup/GIF/storyboard não estavam no checkout desta execução.
- Design doc e plano técnico completos adicionados; o app funcional ainda não foi iniciado.

## Atualização de execução — 09/12/2026, etapa web/API

- Criada a base Next.js 16 + React + TypeScript com layout responsivo e sessão de supino registrável localmente, incluindo carga, repetições, RIR, conclusão e indicador de fila offline.
- IndexedDB usa transações para persistir sessão/séries e outbox. Testes verificam persistência, operação enfileirada e bloqueio de série após concluir; o primeiro teste revelou que as requisições IndexedDB precisavam ser desembrulhadas corretamente e a falha foi corrigida.
- O visualizador Three.js carrega o GLB via rota Next.js. Build de produção e smoke HTTP retornaram a página e o GLB real (3.234.276 bytes, MIME `model/gltf-binary`). Ainda falta inspeção visual em navegador de usuário e aparelho físico.
- Criada API FastAPI inicial, migração PostgreSQL e contratos básicos de catálogo e sync. Testes de API passaram sem banco configurado; push/pull com PostgreSQL real ainda não foi exercitado.
- `npm run lint`, `npm run typecheck`, `npm test`, `npm run build` e `pytest -q`: aprovados (2 testes web e 2 testes API). Build serviu página e GLB no smoke HTTP.
- A autenticação não foi definida nem conectada; endpoints de dados exigem configuração de desenvolvimento e não estão liberados para produção. Sincronização ainda não está conectada à outbox do navegador.
- Escopo preservado. Planejamento de treinos, exercícios com busca/detalhe, histórico e progressão, educação/monitoramento, perfil, login real, sincronização robusta, CI, segurança, LGPD e fluxo de treinador seguem no roadmap.
