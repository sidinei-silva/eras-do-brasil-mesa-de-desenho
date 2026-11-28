# Cena 03, a Árvore (abertura): como foi feito (v3)

"E no meio disso tudo / uma Árvore se erguia". Quadro de cutscene **320×180** (×6 = 1920×1080), paleta **B2**.
Versões antigas: `_v1/` (escura, só a fenda) e `_v2/` (base da copa reta, lua chapada no tronco). Comparação: `cutscene_opening_tree_ref_compare_v2_v3_x4.png`.
v3: cachos pendurados em alturas diferentes na base da copa; lado da lua no tronco com sulcos em 3 tons frios
(`#8E8388`, `#5E5664`, `#45383E` sobre `#392A31`) e lascas marrons `#5C3F35`, postos à mão (`MOON_STROKES_L/_B`).
Feito por script, sem Lua: `cd cutscene_opening_tree_ref_gen && python3 -B build.py`.

**Duas luzes.** A lua, fria, de cima à esquerda, desenha a paisagem: céu, serra, caatinga, mandacaru, chão, o alto
da copa e a borda esquerda do tronco. A sombra da Árvore cai para a direita, no chão. A fenda dourada (aprovada; o
magenta fica para a ferida da cena 07) é o destaque e a única luz quente forte. A legenda (x 210–310) fica sobre o
céu `#1F1C3E` / `#2E3A72` com estrelas fracas, escura o bastante para texto claro.

## Camadas (de baixo para cima)

`ceu` (2 faixas com borda em onda, estrelas postas à mão) → `horizonte` (serra com a encosta da lua 1 px mais
clara, moitas de caatinga, mandacaru) → `chao` (terra da lua por distância; perto da Árvore, anéis da fenda, porque
o chão é plano; sombra da lua; poça) → `tronco` (cilindro: quente perto da fenda, frio na borda esquerda, sombra à
direita; rachaduras com a parede virada para a fenda clareando) → `copa` (cachos de 3–4 lóbulos, cada lóbulo como
uma bola: lua no alto à esquerda, sombra embaixo à direita, dourado embaixo dos cachos virados para a fenda) →
`raizes` → `veios` → `lendas` → `particulas` → `guia` (oculta). Tag `tree_loop`, 8 quadros, 125 ms (8 fps).

## Ferramenta que eu usaria à mão

- Céu e serra: balde por faixa e lápis para tirar a borda reta; estrelas, uma a uma.
- Tronco: laço vertical seguindo o cilindro (sem anel): faixa fria fina à esquerda, ouro estreito em volta da fenda
  descendo pelo comprimento, sombra à direita.
- Copa: pincel redondo por lóbulo, depois a borda roída; um brilho de lua por cacho de cima.
- Raízes: pincel afinando; cada uma com tamanho, ângulo e grossura própria (corcova atrás, longa à esquerda, dobra
  à direita, curta e funda na frente, fina e longa na frente).
- Iara: maior (22 px sentada), na pedra, com borda fria `#78C2B8` / `#2E7F8E` da poça e quente da fenda.

## O que muda entre os quadros

Pulso da fenda (`PULSE`: 0, +1, +2, +2,4, +1,6, +0,6, −0,5, −0,9), que mexe no ouro do tronco, da raiz, do chão e de
baixo da copa. Mexem também os cachos pendurados, as faíscas, a fumaça do cachimbo, a brasa, o cabelo do Curupira
(8 desenhos), o reflexo na poça e 4 estrelas que piscam. A lua não muda.

## Arquivos

- `cutscene_opening_tree_ref.aseprite`, `_x6.gif` (8 fps), `_1080p_10s.mp4` (24 fps, cada quadro dura 3, 10
  voltas), `_preview_x4_3frames.png` (quadros 1, 4 e 8), `_compare_v2_v3_x4.png` (quadro 4, v2 × v3).

```sh
G=cutscene_opening_tree_ref_gen/_frames N=cutscene_opening_tree_ref
ffmpeg -framerate 8 -i $G/f%d.png -vf "scale=iw*6:ih*6:flags=neighbor,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" -loop 0 ${N}_x6.gif
ffmpeg -stream_loop 9 -framerate 8 -i $G/f%d.png -vf "scale=1920:1080:flags=neighbor,format=yuv420p" -r 24 -c:v libx264 -crf 10 -tune animation -t 10 ${N}_1080p_10s.mp4
```

## Limite honesto

São calculados: a queda da luz da fenda, o lado de cada volume que pega a lua (cilindro do tronco, bolas da copa,
topo das raízes) e o pincel ao longo dos caminhos. As bordas tortas vêm de tabelas escritas à mão (`JIT`, `MOTTLE`,
`TRUNK_J`, `SKY_J`, `GROUND_J`, `LEAF_EDGE`). O resto é posto à mão.
