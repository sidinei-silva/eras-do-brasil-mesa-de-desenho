# Cena 08: estudo ×2 das figuras 1A, 2A, 3C, 5C e 6B, como foi feito

Gerador: `../cutscene_opening_tear_ref_gen/figures_study.py`. Uma folha com 5 células de 64×80 (pés em y=74):
em cima a cor, embaixo o teste de silhueta (tudo `#1A1515`). Escala ×2 da cena.

## Proporção
Adultos com 36 px de corpo e cabeça de ~5,8 px: 6,2 cabeças (marcas na camada `guia`). Na cena, ~18 px.
Curupira com tamanho de menino (~28 px aqui). Iara cortada na linha d'água (y 60), água na cintura.

## Camadas
`guia` (oculta) · `fig_1A` · `fig_2A` · `fig_3C` · `fig_5C` · `fig_6B` · `silhuetas` · `fundo_neutro`.

## Ordem (cada figura)
Esqueleto à mão (cabeça, ombros, quadril, joelhos, tornozelos, cotovelos) → volumes (segmentos grossos, discos,
polígonos) de trás para a frente → cor por região com luz de cima à esquerda → mãos e detalhes pixel a pixel →
contorno de 1 px. Todas olham para a esquerda, para o Rasgo.

- **1A:** apontando a 45°, chapéu de palha, camisa crua, calça anil, base larga.
- **2A:** passo largo para trás, tronco jogado para trás, antebraços diante do rosto, saia vermelha, coque.
- **3C:** vaqueiro de gibão e chapéu de couro de meia-lua, braços em V; a enxada cai solta ao lado.
- **5C:** Curupira de braços abertos, tanga de folha, cabelo de fogo (vermelho por fora, amarelo, núcleo claro),
  pés virados para trás (dedos para a direita).
- **6B:** Iara dentro do açude, braços erguidos, cabelo longo molhado caindo nas costas e uma mecha no peito.

## Ferramenta à mão
Lápis de 1 px; Linha para os membros; o fogo à mão, língua por língua.

## Rodada 2 e redução para a cena (28/11/2026)
- Ajustes ×2: 1A com o braço longe da aba; 2A com um antebraço diante do rosto e o outro braço jogado para trás;
  3C com chapéu pardo (terra), diferente do gibão; Iara com o cabelo junto do corpo, o braço separado, o rosto livre
  e a nadadeira da cauda fora d'água ao lado dela.
- Redução: `../cutscene_opening_tear_ref_gen/figures_scene.py`. Cada figura redesenhada à mão em texto (ASCII), pixel
  a pixel, com contorno de 1 px por fora; adultos com ~18 px (cabeça de 3 px). Folha de revisão:
  `char_tear_figures_scene_ref_x8.png` (cor em cima, silhueta embaixo).
- Na cena (`40_figuras`), por lista à mão (`FIG_PLACES`), espalhadas em profundidade no chão livre; sombra de contato
  sob cada uma. Saci com o redemoinho (voltas de trás escuras, da frente claras, uma volta na cintura). Curupira com
  5 pegadas atrás dele, com o dedo para a direita, ao contrário de onde ele vai. Iara na água até a cintura, com anel
  claro em volta e a nadadeira ao lado. A enxada do vaqueiro cai como objeto com contorno.

## Rodada 3 na cena (30/11/2026)
- Espalhadas pelo povoado, cada uma num lugar com função (lista `FIG_PLACES`), ≥ 20 px entre elas, nenhuma na
  legenda, tamanho pela distância: 3C (rua, fundo) 10 px · 1A (rua, frente do bloco) 12 px · 2A (quintal, atrás da
  porteira) 14 px · Saci (chão aberto do meio) 13 px + redemoinho · Iara (açude) · Curupira (borda de baixo à
  direita) 18 px.
- Pessoas de costas ou três-quartos, viradas para o Rasgo; Curupira andando para a esquerda (pegadas de 3 px atrás,
  dedo para a direita); Iara com o queixo nos braços apoiados na margem, cabelo espalhado na água, cauda verde.
- Contorno seletivo (`DARK`: tom mais escuro de cada parte); preto só no contato com o chão; contraluz `#9C2470` de
  1 px no lado esquerdo, metade de cima.
- Uma subcamada por figura: `40_fig_1A`, `40_fig_3C`, `40_fig_2A`, `40_fig_saci`, `40_fig_iara`, `40_fig_curupira`.
  A porteira do quintal cobre as pernas da 2A (a cena tira da subcamada os pixels que a cerca cobre).
- A casa meio da borda direita foi para x 324 para abrir a passagem do Curupira.

## Rodada 4 na cena (30/11/2026): profundidade
- Primeiro plano (faixa de baixo): 2A com 27 px junto da casa da frente, pernas à vista; Curupira com 28 px
  entrando pela direita, andando, 3 pegadas atrás. Redesenhados à mão a partir dos estudos ×2.
- Iara em pé na água até a cintura, três-quartos para o povo; a cauda verde sai da água nas costas dela, na linha
  d'água, e se curva para cima até a nadadeira.
- Saci: cone do redemoinho mais largo (raio 4,5 → 12), para as voltas passarem por fora do corpo dos dois lados.
- 1A com o braço de apontar de 5 px; contraluz das figuras do fundo (1A, 3C) só no terço de cima.
