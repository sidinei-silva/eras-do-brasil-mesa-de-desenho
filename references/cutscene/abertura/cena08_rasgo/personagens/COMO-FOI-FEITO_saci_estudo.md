# Saci no redemoinho: estudo ×2 (cena 08), como foi feito

Gerador: `../cutscene_opening_tear_ref_gen/saci_study.py`. Quadro separado de 72×88, fundo neutro, escala ×2 da cena
(corpo do Saci com 30 px aqui; ~15 px na cena). Pose escolhida: 4C.

## Camadas (de cima para baixo)
`guia` (oculta: chão, eixo do cone, topo da cabeça e pé) · `redemoinho_frente` · `saci_linhas` · `cachimbo` ·
`saci_gorro` · `saci_roupa` · `saci_pele` · `sombra` · `redemoinho_tras` · `fundo_neutro`.

## Ordem
1. Linha de ação em C, da ponta do pé até a mão de trás: o corpo gira com o vento.
2. Esqueleto à mão (cabeça, ombros, quadril, uma perna, braços erguidos), volumes por cima, silhueta.
3. Cor por região; luz de cima à esquerda (beira de cima/esquerda clara, de baixo/direita escura); braço de trás
   mais escuro. Contorno `#1A1515` de 1 px em volta da silhueta.
4. Redemoinho: duas faixas de poeira em hélice (3 voltas) num cone torto, estreito no chão e largo em cima.
   O trecho que passa atrás do Saci vai para `redemoinho_tras` e escurece; só uma volta da frente cruza o corpo (na
   canela), para ele continuar lendo. Saia de poeira no chão, folhas secas e gravetos soltos.

## Ferramenta à mão
Lápis de 1 px. A hélice se faz com a Linha em arcos curtos, alternando a camada (frente/trás) a cada meia-volta.

## O que muda na animação (depois)
A hélice gira (a fase avança) e as faixas trocam de camada ao passar por trás; o gorro balança; folhas sobem.
