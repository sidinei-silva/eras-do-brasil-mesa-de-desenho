# Cena 08, O Rasgo: cenário em plano geral (composição B), como foi feito

Gerador: `cutscene_opening_tear_ref_gen/scene.py`. As peças vêm do kit (`kit.get`) e são postas por listas
escritas à mão (`PLACES_FUNDO`, `PLACES_MEIO_FUNDO`, `PLACES_MEIO`, `PLACES_FRENTE`), nunca por laço.
Saída: `cutscene_opening_tear_ref_scene.aseprite` (1 quadro), `_scene.png` (1×), `_scene_x4.png`, `_scene_guide_x4.png`.

## Camadas (módulo 16)

| Camada | O que tem |
| --- | --- |
| `90_guia` | caixa da legenda, horizonte (y 62), terços, chão livre das figuras (oculta) |
| `70_fx` | fumaça do fogão (sinal de vida), poeira |
| `60_luz` | magenta pousado no que olha para o rasgo: chão claro do lado esquerdo, quina esquerda da cal, beira clara do telhado, beira da copa |
| `50_frente` | moitas cortando a borda de baixo |
| `40_figuras` | vazia, as figuras vêm depois da aprovação |
| `30_meio` | casa da frente (meio B), cercas, varal, pote, açude, a racha grande até o terreiro |
| `20_meio_fundo` | capela longe no alto, cruzeiro no largo, bloco de 3 casas longe, quintal com juazeiro e cerca, bloco de 2 casas |
| `10_fundo` | serra, chão inteiro, a Árvore (como a da cena 03), casinhas de horizonte no pé do tronco, alto da capela, largo, rua |
| `00_ceu` | céu e o Rasgo: fundo `#3A1030`, faixa `#9C2470` fina e irregular, só os dentes da borda e os fios acesos; tira de pano à mão |

## Ferramenta à mão
O contorno do Rasgo com o Lápis, dente por dente, e os fios com 1 px. A tira em pixel a pixel (frente, dobra, avesso).
A copa com o Lápis em cachinhos de 4 a 6 px. As peças são coladas pelo ponto de apoio; depois a costura (sombra de
contato e poeira clara no pé das paredes).

## Sinais de vida (5)
Fumaça de fogão, varal, cerca de vara, cruzeiro, juazeiro com sombra.

## Rodada 2 (28/11/2026)
- **Rasgo como pano:** talho em lente com as duas pontas à vista (nasce num V rasgado no alto da copa). Da borda
  para dentro: aba enrolada mostrando o avesso (`#2E3A72`/`#1F1C3E`, largura à mão por trecho), dobra de fora em
  azul claro onde a aba vira, espessura acesa de 1 px, fios desfiados, faixas quebradas de `#9C2470` seguindo a forma
  (túnel), fundo `#3A1030`. O pano caído é uma tira larga com dobras de 2 px, canto enrolado e barra desfiada.
- **Luz contaminada:** o céu escurece e puxa para o roxo perto do rasgo (manchas, não anéis); contraluz magenta de
  1 px na beira esquerda das casas, capela, cruzeiro e Árvore; chão tingido em manchas em volta da racha e no pé da
  Árvore. O lado direito de tudo fica com cor de sertão.
- **Lado direito:** juazeiro (meio) junto do açude, curral com 4 trechos de cerca e uma cabra, casa meio cortada na
  borda direita. Dentro da legenda, só longe e sem contraste: 3 casinhas no horizonte, roçado seco, cerca fina.
- **Cercas (12 trechos, A reta, B velha, C porteira):** adro da capela (3), quintais atrás dos blocos (2), porteira
  do quintal do juazeiro (1), quintal da casa da frente (2), curral (4). As de longe são a versão nova `cerca_longe`.
- **Retoques:** copa em cachinhos de 6 formas, frontão da capela longe com ombro reto e volutas, açude com margem
  comida pela seca e anel de lama de largura variável, moita de moldura no canto de baixo à esquerda.

## Rodada 3 (28/11/2026)
- Saíram a rachadura do chão e a racha da copa; a única fenda acesa na Árvore é a do tronco. Ficou o chão tingido
  em manchas no pé da Árvore.
- O Rasgo nasce ACIMA da copa (ponta em x 110, y 8) e se abre para a esquerda e para baixo, no céu ao lado da copa.
- Borda: aba enrolada de 4–6 px (crista azul clara, pano, avesso, avesso fundo), 1 px aceso só na linha onde o pano
  rompe, fios curtos saindo dela. Miolo: degradê quebrado em cachos, `#9C2470` na borda, `#3A1030` no centro.
- Céu: saiu a mancha azul-escura; só um leve escurecer do azul e da névoa perto do talho.
- Contraluz de 1 px só na parede da casa meio e da capela, no cruzeiro e no tronco à vista.
- Juazeiro do açude com cores puxadas para o cinza-verde (`ATM_GREEN`); moita de moldura com 14 cachos de folha;
  cabra inteira na frente do curral.
- Apagados (com OK): cenário v1 (`_bg*`, `build.py`, `_frames/`) e miniaturas de composição (`_compo*`, `compo.py`).

## Pendência para a passada de continuidade
- **Rasgo como tecido:** cenário aprovado em 28/11/2026 com o Rasgo como está. Se, depois da animação (pano e tira
  ondulando devagar, fios balançando), ele ainda não ler como tecido, fazer um **estudo ×2 isolado do pano rasgado**
  (aba enrolada, espessura, fios, tira com dobras) e só depois levar de volta para a cena.
