# App Treino

Aplicativo completo de treinamento físico, com praticantes individuais como público inicial e expansão futura para personal trainers. Stack aprovada: Next.js + TypeScript, Python FastAPI, PostgreSQL e IndexedDB/offline.

## Estado da execução

- Blender 4.3.2 foi executado via CLI; personagem anatômico detalhado, rig próprio de 20 ossos, pesos normalizados, IK das mãos e movimento cíclico de supino foram produzidos.
- GLB glTF 2.0 exportado com skin e seis clips; tamanho aproximado de 3,2 MB. HTML Three.js carrega o GLB real em lugar do protótipo geométrico reprovado.
- Render estático, rig/pesos/poses e estrutura do GLB passaram verificações locais. O validador confirma as mãos a 1–3 mm do eixo da barra nos cinco quadros-chave. A pose ainda precisa de revisão biomecânica e teste em celulares físicos. O navegador de teste remoto não acessou o servidor local porque a camada de acesso exigiu um bearer token.
- A fundação do app começou: dashboard responsivo, registro offline de sessão/séries em IndexedDB, outbox local, visualizador Three.js integrado ao GLB, API FastAPI com migração PostgreSQL e endpoints iniciais de catálogo/sync. O ciclo de sessão local e a entrega HTTP do modelo foram validados.
- Esta ainda não é uma versão completa nem pronta para uso real: autenticação, persistência/sincronização ponta a ponta, planejamento, catálogo navegável, histórico detalhado, educação, revisão profissional e teste em aparelhos continuam pendentes.

## Documentação

- [Decisões e contexto](docs/00-gestao/DECISOES_E_CONTEXTO.md)
- [Handoff](docs/00-gestao/PROMPT_HANDOFF_CHATGPT_WORK.md)
- [Visão e requisitos](docs/01-produto/VISAO_E_REQUISITOS.md)
- [Design doc do produto](docs/01-produto/DESIGN_DOC_PRODUTO.md)
- [Benchmark](docs/02-pesquisa/BENCHMARK_APLICATIVOS.md)
- [Dataset e fontes](docs/02-pesquisa/DATASET_EXERCICIOS_E_FONTES.md)
- [Arquitetura e stack](docs/03-tecnologia/ARQUITETURA_E_STACK.md)
- [Plano técnico](docs/03-tecnologia/PLANO_TECNICO_IMPLEMENTACAO.md)
- [Direção visual](docs/04-design/DIRECAO_VISUAL_E_ANIMACAO.md)
- [Assets visuais](docs/04-design/ASSETS_VISUAIS.md)
- [Legal e licenças](docs/05-legal/LEGAL_E_LICENCAS.md)
- [Roadmap](docs/06-gestao/ROADMAP_E_PENDENCIAS.md)

## Executar o protótipo Three.js

```bash
blender -b -t 4 --python prototypes/blender/gerar_personagem_anatomico.py
python -m http.server 8000
```

Abra `http://localhost:8000/prototypes/three-supino/prototipo_three_supino.html`. Validações e detalhes estão em `prototypes/blender/README.md`.

## Aplicativo e API

Web: `cd apps/web && npm ci && npm run dev`. API: veja `apps/api/README.md`; exige PostgreSQL para catálogo e sincronização. Testes locais: `cd apps/web && npm run lint && npm run typecheck && npm test && npm run build`; API: `cd apps/api && pytest -q`.

## Regra de trabalho

Preservar decisões, requisitos, investigações, fontes, licenças, referências e pendências. Desenvolver módulos integrados sem reduzir o escopo aprovado. Não declarar biomecânica validada sem revisão profissional.
