# CSA Treino · web

Interface Next.js responsiva para registro de treino individual, pronta para armazenar sessões e séries localmente e carregar mídia GLB com Three.js.

## Requisitos e comandos

- Node.js 20.9 ou superior.
- `npm ci` instala as dependências travadas.
- `npm run dev` inicia o servidor local.
- `npm run lint`, `npm run typecheck`, `npm test` e `npm run build` validam o frontend.

## Estado funcional

A tela Hoje permite iniciar uma sessão de supino, gravar carga/repetições/RIR, concluir e manter o histórico local após recarregar. A outbox grava operações para sincronização futura. A rota `/api/character/model` serve o GLB mantido em `../../assets/character/`. O visualizador usa controles de órbita, pausa e velocidade.

Treinos planejados, catálogo completo, histórico detalhado, perfil e sync remoto ainda estão em implementação. Não usar os endpoints de desenvolvimento da API em produção; autenticação e configuração de PostgreSQL precisam ser concluídas.
