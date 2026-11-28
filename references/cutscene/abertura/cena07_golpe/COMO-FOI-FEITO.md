# Cena 07, o golpe na Árvore (abertura): como foi feito (v3)

Quadro **320×180** (×6 = 1920×1080), paleta **B2**, 8 quadros de 125 ms (tag `strike_loop`).
Câmera, céu, tronco e animação são os da v2 (ver `_v2/COMO-FOI-FEITO.md`). A v1 está em `_v1/` e a v2 em `_v2/`.
Comparação: `cutscene_opening_strike_ref_compare_v2_v3_x4.png` (quadro 1, v2 à esquerda).
Feito por script, sem Lua: `cd cutscene_opening_strike_ref_gen && python3 -B poses_v3.py && python3 -B estudo_x2.py && python3 -B build.py`.

## O que mudou na v3

1. **Agripino a partir do da cena 06** (`poses_v3.py`): mesmos volumes de `figuras.agripino`.
   - Igual à cena 06: cabeça r=7, chapéu de aba 15 com copa 6×8, pernas e braços com a mesma grossura, ~6,5 cabeças.
   - O paletó foi refeito ao longo da coluna inclinada (o polígono da cena 06 só serve em pé e virava um ovo
     nas costas). Ele mantém a corcunda e a largura, e a aba cai do quadril até o joelho.
   - Folha de 3 silhuetas: `personagens/strike_v3_thumbnails_ref_x2.png`. Escolha do Sidinei: **A** (estocada:
     perna de trás reta empurrando o chão, tronco a 45°, braços esticados, peso indo para o ferro).
   - Estudo ×2 com cor e contraluz: `personagens/strike_v3_agripino_x2_color_ref.aseprite`.
   - Na cena, os volumes são rasterizados de novo em 0,97 (~80 px inclinado), com o pé da frente na raiz.
2. **Ferro**: barra escura de 3 px. O corpo é `#26262F`, o alto `#45383E` (o nublado) e o baixo `#1A1515`. Só os
   ~4 px da ponta, dentro da fenda, pegam a ferida (`#F04CA8`, depois `#9C2470`).
3. **Ferida**: uma fenda estreita que segue o veio da casca (`SLIT_X`, linha do meio à mão).
   - As bordas esquerda e direita são tortas, cada uma com a sua tabela à mão (`SLIT_JL`, `SLIT_JR`).
   - É mais aberta no ponto onde o ferro entra (`E` = 86, 99), com uma boca pequena 27 px acima.
   - O brilho é creme/`#F04CA8` em `E` e apaga para cima e para baixo (`#9C2470`, `#6E1C22`, `#3A1030`).
   - A casca acende só em volta de `E` (até ~7 px) e segue a volta do cilindro.
   - As 8 rachaduras finas saem de `E`, acendem em seqüência e ficam mais fracas longe do ferro.

## Retoque final (mesma v3)

- Contraluz magenta só no chapéu (lado esquerdo), no rosto, nos braços, nas mãos, no peito e na perna da frente.
  No paletó, só fica o lado do peito, acima do quadril. As costas, a aba de trás e a perna de trás ficam sem
  magenta e ganham o contorno `#1A1515`.
- Casca à esquerda (x 0–50): os riscos finos e retos saíram. Entraram 4 sulcos verticais tortos postos à mão
  (`LEFT_FURROWS`), com 1–2 px de largura e trechos em que o sulco some. Os tons são os da casca da cena 03: fundo
  `#221A25`/`#392A31`, beiço `#5E5664` e lascas `#5C3F35`.

## O que muda entre os quadros

É a animação da v2:
- pulso irregular;
- rachaduras do tronco, depois veios das raízes, depois rachaduras do chão;
- onda no chão;
- folhas e pó;
- chão tremendo 1 px nos quadros 4 e 7;
- aba do paletó.

O pulso agora abre e fecha o brilho ao longo da fenda a partir de `E`.

## Arquivos

`cutscene_opening_strike_ref.aseprite`, `_x6.gif`, `_1080p_10s.mp4` (24 fps, 10 voltas), `_preview_x4_3frames.png`
(quadros 1, 4 e 7) e `_compare_v2_v3_x4.png`.
