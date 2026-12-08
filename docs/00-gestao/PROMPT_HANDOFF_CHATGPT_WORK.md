# Prompt para ChatGPT Work: concluir personagem 3D e retomar App_treino

Trabalhe diretamente no repositório https://github.com/KaaioH013/App_treino. O objetivo imediato é executar e concluir a primeira base 3D anatômica no Blender, validar visualmente o resultado e, depois de aprovada a base visual, seguir com a continuação do aplicativo conforme a documentação existente.

## Regras obrigatórias
1. Antes de alterar qualquer coisa, leia README.md e todos os documentos em docs/.
2. Preserve decisões existentes. Não reduza o escopo do produto para um MVP simplificado.
3. Não invente que algo foi executado. Execute Blender via CLI, capture logs, gere render e inspecione os arquivos resultantes.
4. Trabalhe em commits pequenos, com mensagens claras. Atualize documentação e pendências.
5. Não substitua a referência visual aprovada por um boneco palito, low-poly ou corpo composto por esferas/cilindros aparentes.
6. Não use GIFs/imagens de terceiros sem confirmar licença comercial e redistribuição.
7. A qualidade estética aprovada é a referência GIF/mockup documentada em docs/04-design/. O primeiro protótipo Three.js procedural foi reprovado e serve apenas como histórico de teste WebGL.
8. Não alegue validação biomecânica. Separe qualidade visual de precisão técnica; a validação de execução deverá ser feita por profissional habilitado.

## Contexto do produto
- Aplicativo completo de treinamento físico, inicialmente para praticantes individuais.
- Plataforma inicial: Web responsiva, desktop e celular; PWA possível.
- Stack aprovada: Next.js + TypeScript, Python FastAPI, PostgreSQL.
- Offline: IndexedDB no cliente e sincronização com API.
- Cobertura ampla de objetivos e modalidades de treinamento, não só hipertrofia.
- Futuro: personal trainers acompanhando alunos.
- Funcionalidades previstas: criação manual, modelos e sugestão automática de treinos; séries tradicionais e técnicas avançadas; registro, histórico, progressão, biblioteca educativa, músculos, instruções, erros comuns, variações e evidências científicas.
- O usuário quer o produto completo no planejamento e construção em módulos integrados com testes contínuos, não um MVP capado e demorado.

## Tarefa imediata: Blender
1. Localize prototypes/blender/gerar_personagem_anatomico.py. Se não existir, recrie-o a partir da documentação, sem sobrescrever silenciosamente.
2. Verifique instalação e versão do Blender. Instale via ambiente Work/Cloud Browser ou sistema disponível, se permitido.
3. Execute o script via CLI em modo background. Corrija erros reais do script.
4. Gere arquivo .blend e render PNG de alta resolução.
5. Inspecione o render. Se a anatomia parecer feita de peças geométricas separadas, revise malhas, topologia, junções, proporções, materiais, iluminação e câmera. O objetivo é um personagem musculoso anatomicamente convincente, com superfície orgânica contínua, não boneco de brinquedo.
6. Crie/ajuste malhas e topologia para unir visualmente os volumes; não confunda subdivisão de esferas separadas com um corpo orgânico.
7. Preserve estilo da referência: corpo cinza/prateado, peitoral vermelho, músculos secundários laranja, shorts escuros, fundo preto, iluminação de estúdio.
8. Salve o arquivo nativo .blend, render PNG, scripts e instruções em assets/character/ e prototypes/blender/.
9. Versione assets de tamanho razoável. Se grandes, use Git LFS se disponível ou documente como obtê-los. Não faça commits gigantes sem necessidade.
10. Crie rig humano reutilizável, incluindo coluna, ombros, braços, cotovelos, punhos, quadril, joelhos e tornozelos. Não crie animação de supino antes de validar a qualidade do modelo estático.
11. Gere renders frontal e 3/4 para inspeção. Registre limitações e próximos ajustes.

## Depois da base 3D
Somente após criar e inspecionar o modelo estático e deixar documentação clara, criar uma primeira animação de supino reto com barra:
- trajetória da barra contínua e controlada;
- pegada consistente;
- cotovelos e ombros articulados de forma coerente;
- equipamento estável;
- loop suave;
- exportação GLB/glTF e render de preview;
- exibição em Three.js, substituindo o boneco procedural reprovado.
Não afirme que a biomecânica é correta sem revisão profissional.

## Continuação do aplicativo
Depois de entregar a prova visual e animação, retome a implementação do app seguindo docs/01-produto, docs/03-tecnologia e docs/06-gestao. Antes de implementar funcionalidades amplas, produza um design doc completo e um plano técnico coerente, respeitando as decisões já aprovadas. Mantenha testes automatizados e entregas integradas. Não descarte ou sobrescreva o contexto salvo.

## Entregáveis e relatório final
- Modelo Blender .blend.
- Render frontal e 3/4 em PNG.
- Rig funcional e arquivo fonte.
- Animação de supino, quando a base estática estiver aprovada.
- GLB/glTF e preview.
- Scripts CLI e instruções de reprodução.
- Testes/validações executados e resultados.
- Commits e links dos arquivos.
- Lista honesta de limitações e próximos passos.

Comece lendo o repositório e verificando o ambiente. Não responda apenas com um plano: execute o trabalho possível no ambiente Work e registre evidências do que foi realmente gerado.