# Boneco base (do zero): como foi feito

Um quadro só: parado, de frente (sul), tag `idle_down`. Quadro 64×64, **pivô (32, 56)**, que é a linha da sola.
Paleta B (`references/palettes/eras-sertao_b_ref.gpl`). Desenhado pixel a pixel numa grade de letras (`DRAW` em
`char_base_body_ref_gen/build.py`). O script só troca letra por cor e exporta. Rodar:
`cd char_base_body_ref_gen && python3 -B build.py`.

## Medidas

32 px de altura, cabeça de 9 px (28%), 20 px de largura com o braço na cintura. Peso na perna esquerda da tela,
que fica embaixo do pescoço. A perna solta abre para a direita, com o pé virado para fora. O ombro direito fica
1 px mais alto. O braço esquerdo fica solto do corpo (há um vão a partir do antebraço) e a mão direita fica na cintura.

## Cores (9 + sombra), cada slot com as suas

| Slot | Cores |
| --- | --- |
| contorno (`linhas`) | `#1A1515` (também os olhos) |
| `pele` (rampa média P1) | `#5A3426` `#A8683F` `#D39A6C` |
| `cabelo` | `#3D261C` |
| `camisa` (algodão cru) | `#F0E2B6` luz quente, `#B3ACA2` sombra fria |
| `calca` | `#B89976` base, `#7B7880` sombra fria |
| `sombra` (chão) | `#7C5A3A`, elipse de 1 cor, 1 px para a direita (igual à da casa) |

## Camadas (de baixo para cima)

`guia` (oculta: cruz no pivô, marca de 32 px) → `sombra` → `pele` → `calca` → `camisa` → `cabelo` → `linhas`.

## À mão, eu faria assim

1. **guia:** linha de chão em y=56, cruz no x=32, marca no topo (y=25).
2. **Silhueta** com Lápis de 1 px: primeiro a cabeça (9 linhas), depois os ombros caídos (direito mais alto), o
   braço solto, o triângulo do braço na cintura e as pernas (uma reta embaixo do pescoço, outra aberta).
3. **Cores base** por slot, com Balde (contíguo), cada slot na sua camada.
4. **Sombra** com Lápis: lado direito de cada forma, debaixo do queixo e da barra da camisa. Uma dobra diagonal
   da camisa puxada pela mão.
5. **Luz** com Lápis: franja, lado esquerdo do rosto, braço esquerdo, peito.
6. **Contorno** `#1A1515` na camada `linhas`; olhos de 1 px.
7. **Sombra no chão:** Elipse preenchida, 1 cor, na camada `sombra`.

Entre quadros: não se aplica (um quadro só).

## Ciclos

1. O tronco ficou um bloco (ombros retos, cara de LEGO), as pernas ficaram curtas porque a camisa descia demais, e a
   perna direita, toda cinza, parecia de outra calça. Corrigi: ombros caídos, barra da camisa 2 px mais alta,
   sombra da calça só na borda direita.
2. Havia ruído "claro-escuro-claro" na camisa e a dobra da cintura não tinha direção. Virou uma dobra diagonal
   até a mão, e tirei o pixel órfão da gola.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `char_base_body_ref.aseprite` | camadas e tag `idle_down` |
| `char_base_body_ref_sheet.png` | 64×64, tamanho real, uma linha (só sul por enquanto) |
| `char_base_body_ref_preview_x8.png` | prévia ×8 sobre o chão de teste |
| `char_base_body_ref_tests_x3.png` | boneco \| silhueta \| cinza \| espelho, ×3, sobre o chão |
| `char_base_body_ref_scale_x3.png` | boneco na porta da casa v3 aprovada, mais o retângulo de 40 px, ×3 |
