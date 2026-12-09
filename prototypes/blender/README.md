# Pipeline do personagem anatômico

## Ambiente verificado

- Blender 4.3.2, execução em modo background por CLI.
- Pipeline executado em Linux; a cena renderiza pelo Eevee Next.
- A mensagem EGL de contexto gráfico não impediu os renders. Draco não está disponível nessa instalação; o GLB é exportado sem compressão Draco.

## Gerar novamente

Na raiz do repositório:

```bash
blender -b -t 4 --python prototypes/blender/gerar_personagem_anatomico.py
```

O script lê `assets/character/source/human-muscle-figure-cc0.glb` e recria:

- `assets/character/personagem_supino_v01.blend` — cena editável, esqueleto, IK e animação.
- `assets/character/personagem_supino_v01.glb` — personagem, equipamento, skin e animações.
- `assets/character/anatomia_frontal.png` e `anatomia_3-4.png` — inspeção estática.
- `assets/character/supino_preview.png` — quadro inicial da cena de supino.
- `assets/character/texture_*.jpg` — variantes prata, vermelho e laranja.

Validar pesos, esqueleto, quadros principais e bounds do personagem:

```bash
blender -b assets/character/personagem_supino_v01.blend --python prototypes/blender/validar_personagem.py
```

Validar a estrutura glTF/GLB:

```bash
python prototypes/blender/validar_glb.py assets/character/personagem_supino_v01.glb
```

## Estado e limites

Render estático, rig, pesos de até quatro influências normalizados, IK, animação de cinco poses, exportação GLB, estrutura glTF e alinhamento geométrico mão/barra passaram nos validadores incluídos. O modelo original é uma malha anatômica detalhada, estática e sem esqueleto; o rig, os pesos e a pose de supino são novos e aproximados. O resultado é protótipo visual, não validação de movimento, prescrição ou orientação técnica. Ainda faltam revisão de profissional habilitado, avaliação em aparelhos móveis reais e otimização final para rede móvel.
