# App Treino

Projeto de aplicativo completo de treinamento físico. Este repositório começa como fonte central de documentação, decisões, pesquisas e protótipos do projeto.

## Estado atual

- Produto: aplicativo completo para praticantes individuais de musculação, com visão abrangente de treinamento e expansão futura para personal trainers.
- Plataforma inicial: Web responsiva, com possibilidade de PWA.
- Stack aprovada: Next.js + TypeScript, Python FastAPI e PostgreSQL.
- Prioridade imediata: validar uma biblioteca visual de exercícios com animação anatômica realista.
- Referência visual aprovada: animação de Supino Reto com Barra criada em 08/12/2026.
- Protótipo Three.js procedural: funciona no iPhone, mas o personagem geométrico foi reprovado. Não usar como padrão visual.

## Documentação

- [Decisões e contexto](docs/00-gestao/DECISOES_E_CONTEXTO.md)
- [Visão e requisitos do produto](docs/01-produto/VISAO_E_REQUISITOS.md)
- [Benchmark de aplicativos](docs/02-pesquisa/BENCHMARK_APLICATIVOS.md)
- [Dataset e fontes de exercícios](docs/02-pesquisa/DATASET_EXERCICIOS_E_FONTES.md)
- [Arquitetura e stack](docs/03-tecnologia/ARQUITETURA_E_STACK.md)
- [Direção visual e animação](docs/04-design/DIRECAO_VISUAL_E_ANIMACAO.md)
- [Questões legais e licenças](docs/05-legal/LEGAL_E_LICENCAS.md)
- [Roadmap e pendências](docs/06-gestao/ROADMAP_E_PENDENCIAS.md)

## Próxima tarefa

Produzir uma prova de conceito de personagem humano 3D realista, com rigging e animação de supino, preferencialmente usando Blender para modelagem/rigging/animação e Three.js para exibição no navegador. O padrão de aprovação é a qualidade da referência visual, não o boneco geométrico do primeiro protótipo.

## Regra de trabalho

Manter decisões, hipóteses, fontes, licenças e pendências documentadas. Não descartar requisitos do produto completo para simplificar a prova técnica. Construir em módulos integrados e testar continuamente.


## Continuidade com ChatGPT Work

- Script inicial de geração do personagem: [prototypes/blender/gerar_personagem_anatomico.py](prototypes/blender/gerar_personagem_anatomico.py)
- Prompt completo para executar o Blender, gerar os assets 3D e depois retomar o aplicativo: [docs/00-gestao/PROMPT_HANDOFF_CHATGPT_WORK.md](docs/00-gestao/PROMPT_HANDOFF_CHATGPT_WORK.md)
