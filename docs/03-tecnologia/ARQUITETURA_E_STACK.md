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

## Design e plano de implementação

O [design doc do produto](../01-produto/DESIGN_DOC_PRODUTO.md) consolida os fluxos completos. O [plano técnico](PLANO_TECNICO_IMPLEMENTACAO.md) registra arquitetura, domínio, API proposta, sincronização offline, testes e ordem integrada. Requisitos aprovados foram preservados.

## Primeiro pipeline GLB

Blender 4.3.2 CLI gerou modelo anatômico, rig de 20 ossos, pesos, IK, animação e equipamentos em GLB. O HTML `prototypes/three-supino/prototipo_three_supino.html` carrega os clips GLB e oferece controles de reprodução, velocidade, progresso e câmera. O arquivo tem 1 skin, 6 clips e cerca de 3,2 MB. Estrutura e pesos passaram validações locais. Ainda falta validar visualmente em celulares e revisar biomecânica; modelo e movimento não são conteúdo de treino aprovado.
