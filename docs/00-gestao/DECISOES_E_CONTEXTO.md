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
