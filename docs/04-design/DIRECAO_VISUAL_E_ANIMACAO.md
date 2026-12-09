# Direção visual e animação

## Padrão aprovado

Em 08/12/2026, o usuário aprovou o mockup e o GIF de Supino Reto com Barra como referência de qualidade.

Características:
- Personagem anatômico musculoso, aparência 3D realista, sem aspecto de boneco palito.
- Anatomia cinza/prateada.
- Músculos principais destacados em vermelho e secundários em laranja.
- Banco, barra, anilhas e suporte convincentes.
- Fundo escuro e interface premium com detalhes roxos.
- Etapas: posição inicial, descida, ponto inferior/alongamento e subida.
- Painel de músculos, equipamento, nível, instruções, dicas e erros comuns.
- Controles de reprodução, velocidade e ângulo/câmera.

## Aprovado x reprovado

Aprovado: aparência do mockup e animação GIF gerada por quadros. O usuário aprovou como padrão visual, com exigência de que o movimento seja animado de verdade.

Reprovado: boneco procedural Three.js composto por esferas, cilindros e cápsulas. Nos prints do iPhone, o corpo tinha proporções ruins, anatomia não convincente e aparência de brinquedo. Não tentar salvar esse modelo apenas com iluminação, cores ou CSS.

## Próxima abordagem técnica

1. Encontrar ou produzir modelo humano 3D de alta qualidade, com anatomia convincente e licença compatível.
2. Preparar rigging no Blender.
3. Criar animação de supino com trajetória da barra e articulações coerentes.
4. Exportar GLB/glTF com materiais e animação.
5. Renderizar no Three.js.
6. Permitir câmera, pausa, reprodução, velocidade e seleção de etapas.
7. Destacar grupos musculares por materiais/partes anatômicas, sem marcadores rudimentares.
8. Testar iPhone e desktop, tamanho dos arquivos e desempenho.
9. Revisar execução e biomecânica com profissional habilitado antes de apresentar instruções como validadas.

## Critérios mínimos de aprovação

- Silhueta humana convincente em visão lateral e 3/4.
- Proporções anatômicas consistentes.
- Deformação natural nas articulações.
- Mãos segurando a barra naturalmente.
- Barra e anilhas alinhadas, sem atravessar corpo/equipamento.
- Movimento contínuo, sem saltos.
- Posição superior e inferior distintas.
- Destaque muscular consistente.
- Boa leitura em tela pequena.
- Desempenho aceitável no iPhone.

## Ressalva

O GIF aprovado é referência estética, não prova de biomecânica correta. Foi gerado a partir de quadros e não é um modelo de movimento validado cientificamente.

## Execução técnica iniciada em 09/12/2026

Blender 4.3.2 gerou malha anatômica detalhada, rig próprio com 20 ossos, pesos normalizados, materiais prata/vermelho/laranja e IK de mãos. A animação exportada percorre início, descida, base, retorno e início; o GLB tem 1 skin e 6 clips. A malha estática atende à exigência de não usar boneco palito/geométrico.

A malha das mãos e a barra são alinhadas a 1–3 mm nos cinco quadros-chave por validação geométrica, e o render da posição inferior mostra o contato. A animação continua sendo uma aproximação visual, com deformações e cena que precisam de revisão humana. As zonas de cor são máscaras artísticas sobre uma malha única. Continuar refinamento de marcos anatômicos, pesos, orientação da mão/barra, composição e câmera; só avançar após inspeção da animação, teste em dispositivos e revisão biomecânica profissional.
