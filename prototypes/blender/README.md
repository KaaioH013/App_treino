# Primeiro personagem anatômico no Blender

Script: `gerar_personagem_anatomico.py`

## Como executar

Com Blender instalado e disponível no PATH:

```bash
blender -b -t 4 --python prototypes/blender/gerar_personagem_anatomico.py
```

O script cria e salva:
- `personagem_anatomico_v01.blend`
- `personagem_anatomico_v01.png`

O script usa a API Python do Blender, materiais PBR, volumes anatômicos suaves, iluminação de estúdio e câmera 3/4.

## Estado de validação

**Ainda não executado nem renderizado.** O ambiente usado para preparar o script não tem Blender instalado e não conseguiu acessar a internet para instalá-lo. Portanto, o arquivo é um primeiro gerador preparado, não um resultado validado.

## Objetivo desta versão

Validar silhueta, proporções, volumes musculares e materiais de um personagem anatômico cinza, com peitoral vermelho e músculos secundários em laranja. Não inclui rigging nem animação nesta versão. A próxima etapa, após conferir o render, é corrigir a anatomia e preparar um rig.
