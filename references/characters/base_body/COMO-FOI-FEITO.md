# Boneco base v4 (pose neutra): como foi feito

Um quadro só: parado, de frente (sul), tag `idle_down`. Quadro 64×64, **pivô (32, 56)**, a linha da sola.
Paleta B2 (`references/palettes/eras-sertao_b2_ref.gpl`). Parte da v3 (`../_v3_base_body/`): mesma pose, altura
(32 px) e cabeça (9 px = 28%). Grade `DRAW` de `char_base_body_ref_gen/build.py`, pixel a pixel.
Rodar: `cd char_base_body_ref_gen && python3 -B build.py`.

## O que mudou da v3

- **Calça** um passo acima: sombra `#2E3A72` (cinza 60, contra 22 do contorno; na v3 era `#1F1C3E`, 32, e sumia).
  Perna esquerda luz + base, direita base + sombra; o lado de dentro de cada perna é base contra o contorno.
- **Cós** com a largura do tronco (7 px), da cor da calça, sem pontas escuras: deixa de ser cinto.
  O cotovelo agora usa o contorno do tronco e abre 1 px para fora (3 px de largura nessa linha).
- **Mão** de 3 px de altura (y 44–46), só luz e sombra; o polegar é 1 px de luz do lado de dentro (y 45),
  separado dos dedos por 1 px de sombra, e fecha 1 linha antes dos dedos. O braço ficou 2 px mais longo
  (ponta dos dedos no meio da coxa).
- **Camisa** um passo abaixo (base `#C1B49A`, luz `#E0D5B5`, sombra `#8E8388` só na manga e no lado direito);
  sai o `#F0E2B6`. **Rosto** ganha brilho `#E3B288` na testa. Para caber nas 16 cores, o pescoço passa de
  `#5A3426` para a sombra `#8C5236`, e o queixo usa a base para separar dele.

## Cores (16 no boneco + sombra no chão)

| Slot (camada) | Cores |
| --- | --- |
| contorno (`linhas`) | `#1A1515` (também os olhos) |
| `pele` | `#8C5236` sombra, `#A8683F` base, `#D39A6C` luz, `#E3B288` brilho |
| `cabelo` | `#392A31` sombra, `#5C3F35` base, `#85614A` mecha |
| `roupa_cima` (tecido cru) | `#8E8388` sombra, `#C1B49A` base, `#E0D5B5` luz |
| `roupa_baixo` (anil) | `#2E3A72` sombra, `#44609E` base, `#6E92BE` luz |
| `calcado` (couro) | `#5A2620` sola, `#8A4228` tira |
| `sombra` (chão) | `#7C5A3A`, elipse de 1 cor, 1 px para a direita |

## Camadas (de baixo para cima)

`guia` (oculta) → `sombra` → `pele` → `calcado` → `roupa_baixo` → `roupa_cima` → `cabelo` → `linhas`.

## À mão, eu faria assim

1. **Substituir cor** (Shift+R, tolerância 0) na calça: cada tom sobe um passo da rampa de anil; na camisa,
   cada tom desce um passo.
2. **Lápis de 1 px:** apagar as pontas do cós, fechar o contorno do tronco na linha do cós e abrir o cotovelo.
3. **Lápis:** redesenhar as mãos (3 linhas, polegar de 1 px por dentro) e o brilho da testa.
4. Conferir no teste de cinza sobre o chão real.

Entre quadros: não se aplica (um quadro só).

## Ciclos

1. Grade nova. A mão direita (lado da sombra) virou bolha escura sem polegar; a luz da calça descia do cós à
   barra como faixa de jeans.
2. Mãos com o mesmo desenho (polegar de luz nas duas); a luz da calça começa abaixo do quadril (cós e quadril em base).

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `char_base_body_ref.aseprite` | camadas e tag `idle_down` |
| `char_base_body_ref_sheet.png` | 64×64, tamanho real, uma linha (só sul) |
| `char_base_body_ref_preview_x8.png` | prévia ×8 sobre o chão de teste |
| `char_base_body_ref_tests_x3.png` | v3 \| v4 \| silhueta \| cinza, ×3, sobre o chão |
| `char_base_body_ref_scale_x3.png` | v4 na porta da casa v3 aprovada, mais o retângulo de 40 px, ×3 |
