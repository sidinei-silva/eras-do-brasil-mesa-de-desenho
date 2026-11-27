# Casa de taipa e cal (Riacho Fundo) v2: como foi feito

**Objeto (sprite), não tiles.** Quadro 120×96, fundo transparente. Base de **6 × 2 tiles** (parede x=12..107 = 96 px);
altura total ~80 px (5 tiles). **Pivô: (60, 88)**, centro da linha de chão. Paleta: `references/palettes/eras-sertao_b_ref.gpl`
(12 cores, nenhuma de fora). Gerado por script (`env_house_taipa_v2_ref_gen/build.py`, Python sem dependências, sem Lua):
`cd env_house_taipa_v2_ref_gen && python3 -B build.py`. A versão de comparação é `../_v1_casa_taipa/` (intocada).

Alvo de traço: `references/style/anokolisa_deserto/04.png` (câmera topo + frente, sombra curta no chão) e
`references/style/sanctumpixel_deserto/16.png` (objeto sem contorno preto, base mais escura). Só estudo.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `env_riacho_fundo_house_taipa_v2_ref.aseprite` | camadas, paleta B embutida |
| `..._v2_ref.png` | tamanho real, transparente |
| `..._preview_x8.png` | prévia ×8 sobre o ocre do chão |
| `..._tests_x3.png` | silhueta, cinza, espelho, escala (retângulo de 32 px na porta), ×3 |
| `..._vs_v1_x3.png` | v1 \| nova \| retângulo de 32 px, mesma linha de chão, ×3 |

## Camadas (de baixo para cima)

`guia` (grade de 16 px no pivô + linha de chão, oculta) → `sombra_projetada` (1 cor, `#7C5A3A`, à direita e 2 linhas
embaixo, no formato da casa) → `base` (parede de cal, barrado de barro, porta, janela, sombra do beiral na cal) →
`telhado` (água de trás, cumeeira, água da frente; é a parte que cobre o boneco) → `detalhe` (3 imperfeições: reboco
caído, telha torta, telha faltando).

## Medidas

Porta 14×33 (cabe o boneco de 32). Janela 11×10 com uma folha aberta de lado. Parede ~38 px visível, telhado ~40 px.
Beiral passa 3 px de cada lado.

## À mão, eu faria assim

1. **Guia e silhueta** com Retângulo: base 96 px na grade, telhado mais alto que a parede.
2. **Telha canal** com Lápis, fiada por fiada (6 px): capa de 4–5 px (brilho fino de 1 px à esquerda do centro, borda
   direita na sombra), canal escuro, boca da telha de cima arredondada com sombra curta embaixo. Fiadas quase
   alinhadas, com desencontro de 0–3 px por coluna.
3. **Cumeeira** com capotes de 8 px; linha escura embaixo (oclusão). Água de trás numa faixa achatada, mais escura.
4. **Beiral**: boca das capas desce 1 px; na cal, sombra fria em 3–4 linhas, mais funda debaixo dos canais.
5. **Parede**: cal chapada e calma, quina esquerda com luz quente, lateral direita de 2 px na sombra; barrado de barro
   ondulado com 2 escorridos.
6. **Porta e janela**: tábuas de larguras diferentes, uma mais curta, travessas; tramela de ferro.
7. **Detalhe**: reboco caído com varas, borda de cima escura e de baixo clara; telha escorregada; vão com a ripa.
8. **Sombra projetada** em camada própria, 1 cor, Lápis.

Sem dither, sem contorno preto. Peça parada (1 quadro).
