# Dataset de exercícios e fontes de mídia

## Fonte investigada

Repositório: https://github.com/hasaneyldrm/exercises-dataset

Dados observados na investigação:
- README/metadata informam 1.324 exercícios.
- Schema inclui: id, name, category, body_part, equipment, instructions, instruction_steps, muscle_group, secondary_muscles, target, media_id, image, gif_url, attribution e created_at.
- Idiomas indicados para instruções incluem en, es, it, tr, ru, zh, hi, pl, ko e fr. Português brasileiro não aparece como idioma padrão.
- Imagens de thumbnail descritas como 180x180; GIFs também descritos como 180x180.
- O schema não contém campos ricos para erros comuns, dicas avançadas, biomecânica, evidência científica, RIR/RPE ou revisão profissional.

## Limites da investigação

A auditoria foi feita sobre README e schema. Os 1.324 registros individuais ainda não foram baixados, normalizados ou validados um a um. Não assumir completude, qualidade científica ou consistência sem auditoria posterior.

## Licença e mídia

O repositório declara MIT para código/estrutura/dados/textos, mas as imagens/GIFs são atribuídos à Gym Visual e têm restrições separadas. A licença MIT do repositório não comprova direito de redistribuir a mídia.

Decisão do usuário: não iniciar negociação/licenciamento com Gym Visual por custo e burocracia. Não depender desses GIFs no produto.

## Alternativas discutidas

- RepDB Exercise Dataset foi citado como possível fonte de ilustrações estáticas, com exigência de crédito. A informação de licença e condições comerciais deve ser novamente verificada antes do uso.
- Produzir animações próprias.
- Combinar fontes diferentes, verificando licença de cada asset.
- Usar SVG/HTML para elementos auxiliares, sem presumir que isso substitui uma animação anatômica realista.

## Política para qualquer mídia

Registrar fonte, autor, licença, permissão comercial, redistribuição, atribuição exigida, versão e data de verificação. Não usar asset quando a licença específica não estiver clara.
