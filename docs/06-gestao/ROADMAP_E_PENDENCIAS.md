# Roadmap e pendências

## Etapa atual: personagem anatômico e supino em Blender/Three.js

**Concluído tecnicamente nesta passagem:** Blender CLI instalado/executado; modelo anatômico CC0 encontrado e documentado; renders frontal/3⁄4 gerados; rig de 20 ossos e pesos normalizados criados; ciclo de cinco poses com IK e barra/equipamento exportados em GLB; visualizador Three.js substituído para carregar a malha real; validadores de pesos/poses/contato e estrutura GLB adicionados.

**Ainda não aprovado como resultado final:** revisar deformações e proporções da cena; comparar com os binários da referência aprovada quando estiverem disponíveis no checkout; executar o visualizador em navegador e em iPhone/Android reais; revisar biomecânica com profissional habilitado; medir performance em rede móvel. O alinhamento geométrico mão/barra está entre 1 e 3 mm nos cinco quadros-chave, mas não substitui a revisão visual/profissional. Manter esta etapa como bloqueio antes de lançar a biblioteca visual.

## Desenvolvimento do aplicativo completo

Após aprovação do pipeline visual, seguir o plano técnico integral sem reduzir os requisitos:

1. Confirmar as decisões em aberto no design doc e registrar no histórico.
2. Criar base do produto web, API e PostgreSQL com CI, contratos e migrações.
3. Implementar conta/perfil e catálogo de exercícios com fontes/licenças.
4. Implementar planejamento manual/modelos/sugestões e técnicas avançadas.
5. Implementar sessão offline-first, registro por série e recuperação.
6. Implementar sync idempotente, conflitos, histórico, progresso e exportação.
7. Integrar mídia/animação validada e conteúdo educacional rastreável.
8. Implementar monitoramento e recomendações com limites/revisão definidos.
9. Entregar expansão de treinadores com consentimento, permissões e trilha de alterações.
10. Preparar publicação, segurança, privacidade, observabilidade e operação.

## Pendências de produto

Nome/identidade; monetização; objetivos/modalidades da primeira versão utilizável; perfil e dados opcionais; limites de recomendações; nutrição/monitoramento; critérios de dificuldade/evidência; revisores e cronograma do módulo treinador.

## Pendências técnicas

Implementação do app ainda não iniciada; decidir autenticação/hospedagem; definir protocolo final e migração da fila offline; validar em aparelhos reais; validar Three.js em tela pequena; cache e carregamento de mídia; versionamento/hash de assets; CI e ambientes; backups e restauração.

## Pendências legais e de conteúdo

Revisão jurídica sobre prescrição/orientação individualizada, LGPD e dados de atividade física; responsável habilitado e responsabilidade técnica antes de comercializar; revisão científica e biomecânica; conferir licenças de cada dataset, texto, textura e asset.

## Riscos

Realismo e animação podem exigir retrabalho; uma animação visualmente convincente pode estar biomecanicamente errada; a fonte de exercícios ainda não foi auditada individualmente; conflitos offline exigem política explícita; o escopo completo exige controle de integração e não pode ser substituído por protótipo isolado.
