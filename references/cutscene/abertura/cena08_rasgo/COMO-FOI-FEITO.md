# Cena 08, O Rasgo: animação de 8 quadros (125 ms), como foi feito

Gerador: `cutscene_opening_tear_ref_gen/scene.py` (cenário, quadro a quadro) + `figures_scene.py` (figuras).
Detalhes do cenário em `COMO-FOI-FEITO_cenario.md`; das figuras em `personagens/COMO-FOI-FEITO_*`.

## Camadas (de cima para baixo)
`90_guia` (oculta) · `70_fx` · `60_luz` · `50_frente` · `40_fig_curupira` · `40_fig_iara` · `40_fig_saci` ·
`40_fig_2A` · `40_fig_1A` · `40_fig_3C` · `30_meio` · `20_meio_fundo` · `10_fundo` · `00_ceu`.

## O que muda entre os quadros (laço de 8, tag `tear_loop`)
- **Rasgo (`00_ceu`):** a aba enrolada respira ±1 px numa onda que corre pela borda; a crista e os vincos deslizam;
  as pontas dos fios balançam (a raiz fica); o miolo pulsa (o `#9C2470` avança um pouco para dentro no pico, e
  alguns pontos da linha do rasgo viram brasa).
- **Tira caída:** balança mais na barra que em cima; as dobras deslizam 1 px; os fios da barra mudam de tamanho.
- **Fenda do tronco (`10_fundo`):** o trecho aceso e a brasa crescem e encolhem com o pulso.
- **Fumaça e poeira (`70_fx`):** 6 baforadas sobem e deitam para a direita; a poeira corre e sobe.
- **Saci:** o redemoinho dá uma volta inteira em 8 quadros; a volta que cruza o corpo só aparece nos quadros 1, 2,
  5 e 6; acima da cintura nada passa na frente (gorro e braços sempre à vista).
- **Curupira:** o fogo alterna 3 desenhos (sequência 0 1 2 1 0 2 1 2).
- **Iara:** dois anéis de água abrem em volta dela, um a cada 4 quadros.
- Parados: cenário de meio e frente, 1A, 2A, 3C.

## Ferramenta à mão
Linha de tempo do Aseprite com 8 quadros de 125 ms; o Rasgo e a tira redesenhados quadro a quadro com o Lápis
(sem mover a camada inteira); o redemoinho por arcos em duas camadas (frente/trás) trocados a cada quadro.

## Arquivos
`cutscene_opening_tear_ref.aseprite` (8 quadros, camadas com nome), `_sheet.png` (8 quadros em linha, 1×),
`_x6.gif`, `_1080p_10s.mp4` (24 fps, 10 voltas), `_preview_x4_3frames.png` (quadros 1, 4 e 7) e o quadro 0 parado
em `_scene*.png`.

## Pendência para a passada de continuidade
Cena aprovada em 30/11/2026. O Rasgo ainda não lê como tecido depois da animação (a aba se mexe só 1 px e lê
como borda tremendo). Fazer um **estudo ×2 isolado do pano rasgado** (aba enrolada, espessura, fios, tira com
dobras ondulando em onda, não em bloco) e só depois levar de volta para a cena.
