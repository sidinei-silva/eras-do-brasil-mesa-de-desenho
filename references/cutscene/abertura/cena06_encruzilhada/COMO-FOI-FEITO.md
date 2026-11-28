# Cena 06, a Encruzilhada (abertura): como foi feito (v4)

Quadro de cutscene **320×180** (×6 = 1920×1080), paleta **B2**, 8 quadros de 125 ms (tag `crossroads_loop`).
Cenário: o da v2, sem nenhum personagem nem a sombra deles. As versões antigas (v1–v3) foram apagadas em 28/11/2026.

## Personagens: do gesto à silhueta (módulos 12, 13 e 14)

1. Quadro separado em ×2 (`personagens/`): para cada pose, linha de ação → esqueleto (lista de pontos) → volumes →
   silhueta, em camadas `gesto`, `esqueleto`, `volumes`, `silhueta` sobre o azul dos morros `#2E3A72`.
   Script: `cutscene_opening_crossroads_ref_gen/figuras.py` (Python puro, sem Lua).
2. Folha de thumbnails (`personagens/crossroads_thumbnails_ref_x4.png`): 4 Agripinos, 4 homens, 2 duplas.
   Escolha do Sidinei: **Agripino 3** (escutando, uma mão na bengala), **Homem 2** (alto e reto), dupla H2 + A3 com
   o pescoço do homem pouco à frente.
3. Dupla em ×2 com cor e borda de luz, depois reconstruída na escala da cena (×0,5) a partir do esqueleto e dos
   volumes (não é redução de imagem): `cutscene_opening_crossroads_ref_gen/cena.py`. Cabeça e chapéu do Agripino
   redesenhados à mão no Aseprite (a aba virava bico).

Ajustes da dupla em relação ao thumbnail: ombros do homem mais baixos que a cabeça (o chapéu fica acima da linha
dos ombros) e o braço sai da capa na altura do peito, não da cabeça.

## Camadas novas (de baixo para cima, entre as da v2)

| Camada | O que tem | Cores |
| --- | --- | --- |
| `sombra_personagens` (sobre `sombras`) | sombra projetada da dupla, longa para a direita e para baixo (lua de cima à esquerda) | `#1A1515` |
| `homem_sem_rosto` (sobre `mato`) | silhueta, 2 dobras da capa no estilo da v1, borda de luz só no alto e à esquerda | `#1A1515`, `#0E2236`, `#78C2B8` (alto), `#2E7F8E` (baixo) |
| `agripino` | silhueta em contraluz, contorno do lado da sombra, luz só nas bordas de cima, bengala de 1 px | `#221A25`, `#1A1515`, `#8E8388`, `#7B7880` |
| `mao_do_homem` | a mão no ombro, por cima do Agripino | `#1A1515` |

Borda de luz: 1 px, nunca fecha o contorno; a do homem (verde-água) não encosta na do Agripino (cinza quente).
Vão de 1–2 px entre os dois, fora do ponto de contato.

## Ferramenta que eu usaria à mão

Lápis de 1 px para gesto, esqueleto e borda de luz; balde para as silhuetas; seleção + `Shift` para a sombra
projetada (copiar a silhueta, inclinar com Skew e achatar).

## O que muda entre os quadros

- Capa: só a barra de trás e as dobras mexem com o vento (0 → +2 → 0 → −1 px). O resto do homem fica parado.
- Sombra: acompanha a capa.
- Mato e poeira: os da v2, sem mudança.
- Agripino e a mão: iguais em todos os quadros.

## Exportação

`cutscene_opening_crossroads_ref.aseprite`, `_x6.gif`, `_1080p_10s.mp4` (o loop de 1 s repetido 10×, 24 fps,
ampliação sem filtro), `_preview_x4_3frames.png` (quadros 1, 3 e 6). Quadros soltos em `_gen/_frames/`.
