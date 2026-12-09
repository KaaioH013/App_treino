# Design doc do produto

## Estado e visão

Consolida os requisitos já aprovados para orientar a implementação completa. Decisões em aberto continuam pendentes, não são presumidas. Criar um aplicativo completo para praticantes individuais de musculação (uso inicial privado com usuário e amigos), começando pela web responsiva para celular e desktop; PWA possível e apps Android/iOS futuros usando a mesma API. O produto combina planejamento, execução, histórico, progressão, biblioteca de exercícios, educação e monitoramento. Não é apenas contador de séries nem gerador automático de fichas.

## Princípios

1. Registro rápido, confiável, recuperável e offline-first.
2. Flexibilidade avançada sem confundir o fluxo básico.
3. Histórico e progresso explicáveis e rastreáveis.
4. Educação em camadas, com fontes, premissas, limites e nível de evidência.
5. Separar informação geral de prescrição individualizada.
6. Privacidade, segurança, portabilidade e permissões explícitas.
7. Preparar expansão para treinadores sem remover requisitos atuais.

## Áreas funcionais

### Conta e perfil
Cadastro, autenticação, recuperação e encerramento; perfil, objetivos e preferências; unidades, notificações, privacidade, exportação e exclusão. Coleta de dados pessoais/saúde depende de finalidade, retenção, consentimento e controles LGPD definidos.

### Planejamento e treinos
Criação manual, a partir de modelos ou sugestão automática explicável; organização por objetivo, divisão, sessão, dia e blocos; inserir, ordenar, substituir e ajustar exercícios; séries tradicionais, aquecimento, válidas, bi-set, tri-set, drop-set, rest-pause e outras técnicas; carga, repetições, descanso, RIR/RPE, observações e conclusão por série. Prescrição e execução são entidades separadas.

### Sessão em andamento
Iniciar, pausar, retomar e concluir; registro com poucos toques; descanso, notas e desempenho anterior; salvar primeiro em IndexedDB; sincronizar após reconexão; indicar estados pendente, sincronizado, erro e conflito; sobreviver a queda de rede, recarga e fechamento da aba.

### Biblioteca de exercícios
Nome, categoria, equipamento, músculos primários/secundários; instruções passo a passo, dicas, erros comuns/correções, variações e substituições; nível só com critério definido; mídia, ângulos e músculos destacados; busca e filtros; origem, autoria, licença, data e revisão de cada texto/mídia. O GLB de supino deste repositório é protótipo visual, ainda sem biomecânica aprovada.

### Histórico, progresso e recuperação
Histórico íntegro por sessão/exercício/série; comparação entre sessões e períodos; carga, repetições, volume e indicadores definidos; fórmulas, unidades e lacunas explicadas; exportação e restauração documentadas.

### Educação e monitoramento
Fisiologia, anatomia funcional, biomecânica, hipertrofia, força, resistência, condicionamento, periodização, volume, intensidade, frequência, proximidade da falha, recuperação, fadiga, mobilidade, nutrição ligada ao treino e monitoramento. Registrar referências, revisão e evidência; evitar diagnóstico e promessas.

### Treinadores (expansão prevista)
Relação treinador-aluno com convite/aceite/revogação, permissões, atribuição e ajuste de treinos, histórico e evolução autorizados, autoria rastreável, comunicação e controles de privacidade.

## Navegação e telas

- **Hoje**: sessão planejada, retomada e pendências offline.
- **Treinos**: lista, modelos, editor e planejamento.
- **Sessão ativa**: exercícios, séries, descanso, desempenho anterior, mídia e conclusão.
- **Exercícios**: busca, filtros, detalhes, instruções, mídia e fontes.
- **Progresso**: histórico, comparações, indicadores e exportação.
- **Aprender**: conteúdos pesquisáveis, fontes e revisão.
- **Perfil/configurações**: conta, objetivos, privacidade, unidades, sincronização e dados.
- **Treinador**: alunos, permissões, programas e acompanhamento (futuro).

Celular prioriza registro de séries e alvos de toque; desktop prioriza busca, edição e histórico. Acessibilidade, contraste, leitura, teclado e tecnologias assistivas são transversais.

## Modelo conceitual

`User`, `Profile`, `Preference`, `Consent`; `Exercise`, `ExerciseMedia`, `Muscle`, `Equipment`, `ExerciseSource`, `ContentReview`; `WorkoutPlan`, `PlanDay`, `WorkoutBlock`, `PlannedExercise`, `SetPrescription`, `TrainingTechnique`; `WorkoutSession`, `SessionExercise`, `SetLog`, `RestEvent`, `SessionNote`; `ProgressMetric`, `ProgressSnapshot`, `BodyMeasurement` (após decisão de escopo); `SyncOperation`, `Device`, `ConflictRecord`; `CoachRelationship`, `PermissionGrant`, `ProgramAssignment`, `CoachMessage` (expansão). Entidades sincronizadas usam IDs estáveis e timestamps; prescrição e execução não se sobrescrevem.

## Offline, conflito e segurança

Gravar localmente primeiro. Cada operação leva ID idempotente, entidade, versão base, timestamp, dispositivo e payload. A API confirma IDs, devolve versão canônica e trata replay sem duplicar séries. Não resolver conflito silenciosamente por “última gravação”: preservar séries executadas, manter trilha de correção e oferecer reconciliação de edições concorrentes.

Autorizar por dono e relação treinador aceita; validar no servidor; usar criptografia em trânsito, logs minimizados, exportação/exclusão e recuperação. Definir retenção e LGPD antes de produção. Monitorar falha/perda, sync, desempenho e carregamento. Testar unitário, integração, ponta a ponta, acessibilidade e cenários offline/conflito.

## Métricas a definir

Confiabilidade do salvamento e perdas/duplicações; sucesso/latência de sync e conflitos; tempo para registrar série; retenção e conclusão; erros, carregamento e desempenho de mídia. Métricas não são metas de saúde nem substituem teste com usuários.

## Decisões em aberto

Nome/identidade, monetização, modalidades/objetivos da primeira versão utilizável, dados opcionais de perfil, regras/limites das sugestões, nutrição/monitoramento, critérios de nível/evidência, retenção, responsáveis por revisão, cronograma de treinadores e dispositivos de teste.
