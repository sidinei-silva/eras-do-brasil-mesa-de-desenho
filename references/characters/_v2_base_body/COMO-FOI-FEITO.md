# Boneco base v2 (pose neutra): como foi feito

Um quadro só: parado, de frente (sul), tag `idle_down`. Quadro 64×64, **pivô (32, 56)**, a linha da sola.
Paleta B (`references/palettes/eras-sertao_b_ref.gpl`), rampa de pele média da P1. Feito do zero: a v1 fica em
`../_v1_base_body/` só para comparação. Desenhado pixel a pixel na grade `DRAW` de `char_base_body_ref_gen/build.py`
(o script só troca letra por cor e exporta). Rodar: `cd char_base_body_ref_gen && python3 -B build.py`.

## Medidas

32 px de altura, 19 de largura (com as mãos). Cabeça 9 px (28%), pescoço 1, tronco até o cós 7 (y35–42),
gancho em y45, pernas 12 (y45–56). Ombros 15 px (1,7× a cabeça). Simétrico no eixo x=32; assimetria só no
cabelo (risca à esquerda, tufo à direita) e numa dobra da camisa.

## Cores (9 no boneco + sombra no chão)

| Slot | Cores |
| --- | --- |
| contorno (`linhas`) | `#1A1515` (também os olhos) |
| `pele` | `#5A3426` sombra, `#A8683F` base, `#D39A6C` luz |
| `cabelo` | `#3D261C` |
| `roupa` | camisa `#F0E2B6` / `#D8B67A` (sombra no mesmo matiz; também a tira da alpercata), calça de anil `#1B4A68` / `#0E2236` |
| `sombra` (chão) | `#7C5A3A`, elipse de 1 cor, 1 px para a direita |

## Camadas (de baixo para cima)

`guia` (oculta) → `sombra` → `pele` → `roupa` → `cabelo` → `linhas`.

## À mão, eu faria assim

1. **guia:** linha de chão em y=56, eixo em x=32, marca de 32 px.
2. **Silhueta** com Lápis de 1 px: só a metade esquerda e depois espelho (Ctrl+Shift+H na seleção), para a pose
   sair simétrica. Ombro cai em degraus 3-2-1; o braço encosta no tronco até o cotovelo e abre 1 px por linha
   até deixar 1 px de vão nas mãos.
3. **Base** por slot com Balde (contíguo), cada slot na sua camada.
4. **Sombra** com Lápis: coluna direita de cada cilindro (braço, tronco, perna), o pescoço sob o queixo e o cós
   sob a camisa. Manga e tronco se separam pelo `#D8B67A`, não por preto.
5. **Luz:** lado esquerdo do rosto e testa.
6. **Detalhe à mão:** tufo do cabelo, dobra da camisa à esquerda do cós, tira da alpercata.
7. **Sombra no chão:** Elipse preenchida, 1 cor, na camada `sombra`.

Entre quadros: não se aplica (um quadro só).

## Ciclos

1. Cabeça e tronco em caixa, antebraço de 1 px (palito), gancho a 7 px do chão (perna curta, cara de criança) e
   calça `#B89976` com o mesmo valor do chão. Corrigido: ombro em degraus, braço de 2 px, gancho em y45, calça de anil.
2. Metade direita do rosto escura demais (máscara), camisa chapada, cabelo de capacete. Corrigido: sombra só na
   borda, uma dobra no cós, tufo à direita.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `char_base_body_ref.aseprite` | camadas e tag `idle_down` |
| `char_base_body_ref_sheet.png` | 64×64, tamanho real, uma linha (só sul) |
| `char_base_body_ref_preview_x8.png` | prévia ×8 sobre o chão de teste |
| `char_base_body_ref_tests_x3.png` | v1 \| v2 \| silhueta \| cinza \| espelho, ×3, sobre o chão |
| `char_base_body_ref_scale_x3.png` | v2 na porta da casa v3 aprovada, mais o retângulo de 40 px, ×3 |
