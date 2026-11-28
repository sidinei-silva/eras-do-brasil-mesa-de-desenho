# Lamparina na mesa (abertura): como foi feito

Quadro de cutscene **320×180** (×6 = 1920×1080), paleta **B2** (nenhuma cor de fora). Feito por script, sem Lua:
`cd cutscene_opening_oil_lamp_ref_gen && python3 -B build.py`. O script grava o `.aseprite` direto, como na casa de taipa v3.
Fica **fora** da regra "Abertura em xilogravura" da direção de arte, por decisão do Sidinei (27/11/2026).

## Camadas (de baixo para cima)

`parede` (taipa com a luz já pintada) → `mesa` (tampo, quina, pernas; embaixo é breu) → `sombra` (a lata tapa a luz:
disco no tampo em volta da base e faixa na parede logo atrás) → `lamparina` (igual nos 8 quadros) → `chama`
→ `guia` (oculta: centro, terços, área das legendas em x 210–310 e o centro da chama).
Tag `flame_loop` (quadros 1–8, para a frente), 83 ms por quadro (12 fps).

## Ferramenta que eu usaria à mão

- Chama: lápis de 1 px, quadro a quadro, com onion skin ligado.
- Luz na parede e no tampo: laço (seleção à mão) com uma cor por faixa, de fora para dentro, borda torta à mão.
  A cor vai do quente perto (`#D8B67A`, `#C4876A`) ao frio longe (vinho `#4A2226`, `#2E1519`) até o preto `#1A1515`.
- Lata: lápis e linhas; o reflexo é uma faixa vertical clara à esquerda e luz quente do tampo embaixo (`#7C5A3A`, `#A8703E`).
- Remendo, rachaduras, calombos, frestas e veio das tábuas: lápis, um cacho de cada vez.

## O que muda entre os quadros

| Quadro | Altura da chama | Ponta | Pulso da luz (px nas bordas de fora) |
| --- | --- | --- | --- |
| 1 | 16 | no eixo | 0 |
| 2 | 17 | começa a ir para a direita | +0,9 |
| 3 | 18 | à direita (mais alta) | +1,7 |
| 4 | 17 | encolhe, corpo engorda à direita | +1,4 |
| 5 | 17 | volta ao eixo | +0,8 |
| 6 | 16 | vai para a esquerda | +0,1 |
| 7 | 15 | deitada à esquerda (mais baixa) | −0,6 |
| 8 | 15 | endireita para emendar no 1 | −0,9 |

A altura muda no máximo 1 px por quadro, também do 8 para o 1. As bordas de fora andam mais que as de dentro, então
cada borda ganha ou perde 1 tom em quadros diferentes e a luz não "pisca" inteira de uma vez.

## Arquivos

- `cutscene_opening_oil_lamp_ref.aseprite`: camadas e tag.
- `cutscene_opening_oil_lamp_ref_x6.gif`: loop, 1920×1080, cores exatas.
- `cutscene_opening_oil_lamp_ref_1080p_10s.mp4`: H.264, 24 fps (cada quadro dura 2), 15 voltas em exatamente 10 s, sem
  salto na emenda. As cores variam ±1–2 por canal (conversão para YUV), o que não se vê.
- `cutscene_opening_oil_lamp_ref_preview_x4_3frames.png`: quadros 1, 3 e 7 (média, mais alta, mais baixa).

Exportação (depois do `build.py`, a partir desta pasta):

```sh
G=cutscene_opening_oil_lamp_ref_gen/_frames N=cutscene_opening_oil_lamp_ref
ffmpeg -framerate 12 -i $G/f%d.png -vf "scale=iw*6:ih*6:flags=neighbor,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" -loop 0 ${N}_x6.gif
ffmpeg -stream_loop 14 -framerate 12 -i $G/f%d.png -vf "scale=1920:1080:flags=neighbor,format=yuv420p" -r 24 -c:v libx264 -crf 10 -tune animation -t 10 ${N}_1080p_10s.mp4
```

## Limite honesto

A queda da luz é calculada (distância até a chama). A borda torta vem de duas tabelas escritas à mão (`JIT` por setor e
`MOTTLE`, uma grade de 16 px), e o pulso de cada quadro também é escolhido à mão (`PULSE`). Todo o resto é desenho à mão.
