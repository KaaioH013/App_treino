# Visão e requisitos do produto

## Visão

Criar um aplicativo completo de treinamento físico que una registro confiável, planejamento flexível, histórico e progressão, educação técnica e suporte a diferentes objetivos. Não deve ser apenas um contador de séries nem somente um gerador automático de fichas. Deve ajudar o usuário a entender o treino, executar melhor, acompanhar evolução e tomar decisões informadas.

## Público e plataformas

- Inicial: praticantes individuais de musculação.
- Uso inicial privado: usuário e amigos.
- Futuro: personal trainers acompanhando alunos, com permissões e fluxos específicos.
- Inicial: Web responsiva para desktop e celular, com possibilidade de PWA.
- Futuro: aplicativos Android/iOS nativos usando o mesmo backend/API.

## Princípios

1. Registro rápido, estável e confiável. Não perder histórico nem dados.
2. Offline-first no fluxo de treino, com sincronização resiliente.
3. Flexibilidade avançada sem interface confusa.
4. Histórico e progressão explicáveis, não apenas gráficos decorativos.
5. Educação acessível, com aprofundamento quando desejado.
6. Recomendações transparentes, com origem, premissas e grau de evidência.
7. Arquitetura preparada para expansão a treinadores.
8. Privacidade, segurança e controle dos dados do usuário.

## Funcionalidades previstas

### Treinos
- Criação manual.
- Criação a partir de modelos prontos.
- Sugestão automática.
- Organização por sessões, dias, blocos e objetivos.
- Séries tradicionais, aquecimento, séries válidas, bi-set, tri-set, drop-set, rest-pause e outras técnicas.
- Carga, repetições, descanso, RIR/RPE, observações e conclusão por série.
- Substituição de exercícios e ajustes durante a sessão.

### Registro e histórico
- Registro rápido de séries e exercícios.
- Histórico completo e confiável.
- Progressão de carga, repetições, volume e outros indicadores.
- Comparação entre sessões e períodos.
- Recuperação de dados e sincronização offline.

### Biblioteca de exercícios
- Nome, categoria, equipamento, grupo muscular principal e secundários.
- Instruções passo a passo.
- Dicas de execução.
- Erros comuns e formas de correção.
- Variações e substituições.
- Nível/dificuldade quando sustentado por critério definido.
- Mídia demonstrativa, ângulos e músculos destacados.
- Fontes, autoria, licença e revisão de conteúdo rastreáveis.

### Conhecimento e monitoramento
- Cobrir fisiologia do exercício, anatomia funcional, biomecânica, hipertrofia, força, resistência, condicionamento, periodização, volume, intensidade, frequência, proximidade da falha, recuperação, fadiga, mobilidade, nutrição relacionada ao treino e monitoramento.
- Separar educação geral de orientação individualizada.
- Identificar nível de evidência, referências e data de revisão.

### Expansão para treinadores
- Relação treinador-aluno.
- Atribuição e ajuste de treinos.
- Visualização de histórico e evolução mediante permissões.
- Comunicação e acompanhamento, com controles de privacidade.

## Escopo e entrega

O usuário não quer um MVP artificialmente limitado nem uma longa sequência de fases que demore meses até existir algo utilizável. O planejamento deve cobrir o produto completo. A implementação pode ser dividida em módulos integrados, com testes técnicos contínuos e entregas utilizáveis, sem remover requisitos aprovados.

## Requisitos não funcionais

- Responsividade e boa experiência no celular.
- Acessibilidade e legibilidade.
- Offline e sincronização com tratamento de conflitos.
- Segurança de autenticação, autorização e dados.
- Observabilidade, logs e tratamento de falhas.
- Testes unitários, integração e ponta a ponta.
- Importação/exportação e portabilidade dos dados.
- Desempenho e carregamento eficiente de mídias.
