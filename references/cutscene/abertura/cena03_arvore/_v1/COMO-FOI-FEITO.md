# Cena 03, a Árvore (abertura): como foi feito

"E no meio disso tudo / uma Árvore se erguia". Quadro de cutscene **320×180** (×6 = 1920×1080), paleta **B2**
(nenhuma cor de fora). Mesma fórmula da lamparina: escuro, uma fonte forte (a fenda no tronco), queda rápida para o
preto. Espaço da legenda (x 210–310) fica no breu. Feito por script, sem Lua:
`cd cutscene_opening_tree_ref_gen && python3 -B build.py` (grava o `.aseprite` direto, com o `ase.py` da lamparina).

Luz da fenda em **dourado** (`#F0E2B6` → `#F2C14E` → `#D8B67A`): é a vida da Árvore. O magenta E6 fica guardado
para a ferida da cena 07, para o golpe trocar a cor da mesma fenda.

## Camadas (de baixo para cima)

`fundo` (ar em volta, 2 tons de névoa e o breu) → `chao` (terra, pedrinhas e a poça com o reflexo) → `tronco`
(casca, rachaduras escuras e galhos grossos) → `copa` (cachos de folha com luz por baixo, virada para a fenda) →
`raizes` (5 raízes; o topo pega a luz, a borda de baixo escurece e faz oclusão no chão) → `veios` (a fenda e os
veios de luz) → `lendas` (Saci, Curupira, Iara e a pedra dela) → `particulas` (faíscas e fumaça) → `guia` (oculta:
terços, área da legenda e o centro da fenda). Tag `tree_loop` (quadros 1–8), 125 ms por quadro (8 fps).

## Ferramenta que eu usaria à mão

- Fenda: lápis de 1 px, beiço em `#7E3C28`, miolo de fora para dentro em 3 cores; zigue-zague para ler como rachadura.
- Luz no tronco, no chão e na névoa: laço com uma cor por faixa e borda torta, quente perto e fria longe
  (`#D8B67A` → `#A8703E` → `#7C5A3A` → `#5C3F35` → `#45383E` → `#221A25` → `#1A1515`).
- Copa: pincel redondo por cacho, depois a borda roída à mão; luz só na parte do cacho virada para a fenda.
- Raízes: pincel grosso afinando para a ponta; a última linha de baixo, 1 tom mais escuro.
- Lendas: silhueta em `#1A1515` a lápis e 1 px de borda de luz do lado da Árvore. A Iara tem também a borda fria
  da poça (`#2E7F8E`). O gorro do Saci e o cabelo do Curupira são o único vermelho.

## O que muda entre os quadros

| Quadro | Pulso da fenda | Folhas | Faíscas | Outros |
| --- | --- | --- | --- | --- |
| 1 | 0 | paradas | 2 apagando | brasa acesa |
| 2 | +1,0 | 1 cacho vai | 1 nasce | — |
| 3 | +2,0 | 2 cachos | sobem | brasa escurece |
| 4 | +2,4 (pico) | 3 cachos | 3 no ar | reflexo da poça mais forte |
| 5 | +1,6 | voltam | sobem | brasa acende |
| 6 | +0,6 | 1 volta | 1 brilha | — |
| 7 | −0,5 | paradas | apagando | — |
| 8 | −0,9 (mais baixo) | 1 cacho ao contrário | apagando | emenda no 1 |

Em todos os quadros: o cabelo do Curupira (8 desenhos), a fumaça do cachimbo e os traços de reflexo da poça.
As bordas de fora andam mais que as de dentro, então a luz não pisca toda de uma vez.

## Arquivos

- `cutscene_opening_tree_ref.aseprite`: camadas e tag.
- `cutscene_opening_tree_ref_x6.gif`: loop, 1920×1080, 8 fps.
- `cutscene_opening_tree_ref_1080p_10s.mp4`: H.264, 24 fps (cada quadro dura 3), 10 voltas em exatamente 10 s.
- `cutscene_opening_tree_ref_preview_x4_3frames.png`: quadros 1, 4 e 8 (médio, mais alto, mais baixo).

Exportação (depois do `build.py`, a partir desta pasta):

```sh
G=cutscene_opening_tree_ref_gen/_frames N=cutscene_opening_tree_ref
ffmpeg -framerate 8 -i $G/f%d.png -vf "scale=iw*6:ih*6:flags=neighbor,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" -loop 0 ${N}_x6.gif
ffmpeg -stream_loop 9 -framerate 8 -i $G/f%d.png -vf "scale=1920:1080:flags=neighbor,format=yuv420p" -r 24 -c:v libx264 -crf 10 -tune animation -t 10 ${N}_1080p_10s.mp4
```

## Limite honesto

São calculados: a queda da luz (distância até a fenda), a forma das raízes e dos galhos (pincel ao longo de um
caminho posto à mão) e o lado iluminado de cada cacho da copa. As bordas tortas vêm de tabelas escritas à mão
(`JIT`, `MOTTLE`, `LEAF_EDGE`), e o pulso de cada quadro é escolhido à mão (`PULSE`). Fenda, veios, rachaduras,
lendas, cabelo, fumaça, faíscas, folhas e reflexos são desenho à mão (ASCII ou listas de pontos).
