# Arquitetura e stack

## Stack aprovada

- Frontend: Next.js + TypeScript.
- Backend/API: Python FastAPI.
- Banco de dados: PostgreSQL.
- Offline no cliente: IndexedDB.
- Sincronização: API com estratégia explícita de resolução de conflitos.
- Futuro: apps nativos Android/iOS consumindo a mesma API.

## Plataforma

A primeira plataforma é Web responsiva, para desktop e celular. PWA é uma possibilidade para instalação, cache e experiência semelhante a app. Não confundir isso com desenvolver apps nativos desde o início.

## Diretrizes arquiteturais

- Separar frontend, API e persistência.
- Modelar usuários, exercícios, treinos, sessões, séries, técnicas e histórico.
- Preparar permissões e relacionamento treinador-aluno para expansão futura.
- Projetar offline-first para registro durante o treino.
- Garantir idempotência e consistência na sincronização.
- Versionar catálogo de exercícios e assets.
- Registrar origem/licença dos materiais visuais.
- Testes automatizados contínuos.

## Biblioteca visual

Direção atual em investigação:
- Modelagem, rigging e animação no Blender.
- Exportação do personagem e animações em glTF/GLB.
- Three.js para renderização WebGL, câmera e controles no navegador.
- SVG/HTML/CSS para interface, indicadores, legendas e overlays, não para substituir o modelo anatômico.

O primeiro protótipo Three.js usou geometria procedural simplificada. Ele demonstrou que WebGL funciona no navegador externo do iPhone, mas o personagem foi reprovado. Não usar como padrão visual.
