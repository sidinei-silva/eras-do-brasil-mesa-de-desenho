# Boneco base v3 (pose neutra): como foi feito

Um quadro só: parado, de frente (sul), tag `idle_down`. Quadro 64×64, **pivô (32, 56)**, a linha da sola.
Paleta B2 (`references/palettes/eras-sertao_b2_ref.gpl`). Parte da v2 (`../_v2_base_body/`): mesma pose, mesma
silhueta e proporções (32 px, cabeça 9 px = 28%). Desenhado pixel a pixel na grade `DRAW` de
`char_base_body_ref_gen/build.py` (o script só troca letra por cor e exporta). Rodar:
`cd char_base_body_ref_gen && python3 -B build.py`.

## O que mudou da v2

- **Tons por slot:** cabelo 3 (com mecha de luz em cima à esquerda), camisa 3, calça 3, pele 4, alpercata 2.
- **Ombro** em degraus 2-2-1-1 desde o pescoço, com luz no alto do ombro esquerdo.
- **Cotovelo:** na linha 42 o contorno do braço é a própria borda do cós; nenhum par de pretos lado a lado.
- **Mãos e pés** só com luz `#D39A6C` e sombra `#8C5236`; o tom base `#A8683F` tem o valor do chão e sumia.
- **Pé** com 4 linhas: tornozelo, tira de couro no peito do pé, dedos em luz, sola de couro (linha do pivô).

## Cores (16 no boneco + sombra no chão)

| Slot (camada) | Cores |
| --- | --- |
| contorno (`linhas`) | `#1A1515` (também os olhos) |
| `pele` | `#5A3426` pescoço, `#8C5236` sombra, `#A8683F` base, `#D39A6C` luz |
| `cabelo` | `#392A31` sombra, `#5C3F35` base, `#85614A` mecha |
| `roupa_cima` (tecido cru) | `#C1B49A` sombra, `#E0D5B5` base, `#F0E2B6` luz |
| `roupa_baixo` (anil) | `#1F1C3E` sombra, `#2E3A72` base, `#44609E` luz |
| `calcado` (couro) | `#5A2620` sola, `#8A4228` tira |
| `sombra` (chão) | `#7C5A3A`, elipse de 1 cor, 1 px para a direita |

## Camadas (de baixo para cima)

`guia` (oculta) → `sombra` → `pele` → `calcado` → `roupa_baixo` → `roupa_cima` → `cabelo` → `linhas`.

## À mão, eu faria assim

1. Abrir a v2, trocar a paleta pela B2 (Paleta > Carregar) e separar `roupa` em `roupa_cima` e `roupa_baixo`.
2. **Lápis de 1 px:** redesenhar o ombro (tirar o canto) e o cotovelo (apagar o preto duplicado e abrir o braço
   1 px a partir do cós).
3. **Substituir cor** (Shift+R) com tolerância 0: base da pele nas mãos e pés vira luz/sombra; camisa e calça
   ganham a rampa nova.
4. **Lápis:** mecha do cabelo, luz do ombro, dobra da camisa, tira e sola da alpercata.
5. Conferir no teste de cinza sobre o chão real.

Entre quadros: não se aplica (um quadro só).

## Ciclos

1. Grade nova com camisa `#8E8388`/`#C1B49A`/`#E0D5B5` e calça `#2E3A72`/`#44609E`/`#6E92BE`. A camisa ficou cinza-arroxeada,
   com faixa escura na barra da manga (banding), e a calça ficou com cara de jeans de loja.
2. Camisa sobe um passo (sombra `#C1B49A`, base `#E0D5B5`, luz `#F0E2B6`); sai o `#8E8388`.
3. Calça desce um passo (`#1F1C3E`/`#2E3A72`/`#44609E`); cós em `#2E3A72` com as pontas em sombra.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `char_base_body_ref.aseprite` | camadas e tag `idle_down` |
| `char_base_body_ref_sheet.png` | 64×64, tamanho real, uma linha (só sul) |
| `char_base_body_ref_preview_x8.png` | prévia ×8 sobre o chão de teste |
| `char_base_body_ref_tests_x3.png` | v1 \| v2 \| v3 \| silhueta \| cinza, ×3, sobre o chão |
| `char_base_body_ref_scale_x3.png` | v3 na porta da casa v3 aprovada, mais o retângulo de 40 px, ×3 |
