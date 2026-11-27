# Casa de taipa e cal (Riacho Fundo) v3: como foi feito

**Parte da v1** (`../_v1_casa_taipa/`, intocada): mesmo telhado de telha canal e o mesmo tipo de desgaste, com a
**escala nova** (skill, tabela de escala; academia 06; lições em academia 11). Objeto (sprite), não tile.
Quadro **120×96**, fundo transparente, **pivô (60, 92)** = centro da linha de chão. Paleta B
(`references/palettes/eras-sertao_b_ref.gpl`, 11 cores, nenhuma de fora). Gerado por script, sem Lua:
`cd env_house_taipa_v3_ref_gen && python3 -B build.py`.

## Medidas

| Parte | v1 | v3 |
| --- | --- | --- |
| Base (parede) | 68 px | **96 px = 6 tiles** (telhado 104 px, 6,5 tiles) |
| Altura total | ~65 px | **~90 px** (≈ 6 tiles com telhado) |
| Parede, do chão ao beiral | ~27 px | **49 px** |
| Porta | 12×23 | **14×36**, com ~9 px de parede entre a verga e o beiral |
| Janela | 11×10 | 11×10 (mesma), mais à direita |
| Folga da cabeça do boneco de 32 px até o beiral | — | 18 px |
| Folga do retângulo de 40 px (braço levantado) até o beiral | — | 9 px |

## Camadas (de baixo para cima)

`guia` (oculta: grade de 16 px no pivô + linha de chão) → `sombra_projetada` (1 cor, `#7C5A3A`, à direita e 2
linhas embaixo) → `base` (cal com sombra do beiral, quinas, barrado, porta, janela, soleira) → `telhado` (cumeeira e
água da frente; a parte que cobre o boneco) → `detalhe` (desgaste).

## O que veio da v1 e o que mudou

- **Telhado:** mesma receita de capa e canal, cumeeira cedida e capote levantado. Mudou o seguinte. As colunas passam
  de 16 para 21, com larguras de 4, 5 e 6 e capas de 3 ou 4 px. O brilho agora é escolhido fiada a fiada numa
  tabela (`LIT`), e não por fórmula. A luz geral vai da esquerda para a direita: muito brilho à esquerda, quase
  nenhum à direita, e o meio das capas escurece na metade direita.
- **Desgaste do telhado:** telha torta, telha nova clara, telha velha escura (nova), telha faltando com a ripa e um
  caco no beiral.
- **Parede:** 3 remendos de reboco de forma rasgada (quebra reta em cima, ponta que escorre), com ripas que não se
  cruzam. Também 2 escorridos de chuva saindo do beiral, uma mancha de umidade torta subindo do barrado, 2 retoques
  de cal nova e uma rachadura no peitoril.
- **Barrado:** agora em `#7C5A3A`, mais escuro que o chão `#9E7D52`, para contrastar em valor. Altura escolhida à
  mão por trecho, poucos escorridos, manchas de barro seco e de umidade, e respingos na cal.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `env_riacho_fundo_house_taipa_v3_ref.aseprite` | camadas, paleta B |
| `..._v3_ref.png` | tamanho real, transparente |
| `..._preview_x8.png` | prévia ×8 sobre o tile de chão de teste |
| `..._vs_v1_v2_x3.png` | v1 \| v2 \| v3 (com retângulo de 32 à esquerda e de 40 à direita da porta) \| 32 \| 40, ×3, mesma linha de chão |
| `..._tests_x3.png` | silhueta \| cinza \| espelho; embaixo, repetição 3×; tudo sobre o chão |

**Tile de chão:** ainda não existe tile do Riacho Fundo no repo. O script desenha um tile de terra 16×16 só para
teste (ocre com 3 cachos). Ele não é peça.

## À mão, eu faria assim

1. **Guia:** Retângulo de 96 px de base na grade, linha de chão no pivô, e o retângulo de 40 px ao lado da porta
   para marcar até onde o beiral pode descer.
2. **Telhado:** copiar o da v1 e alargar com Lápis, coluna por coluna. Variar as larguras, desencontrar as emendas,
   pôr os brilhos um a um e ir rareando para a direita.
3. **Parede:** Retângulo com a cal; com Lápis, a sombra fria do beiral, a quina clara à esquerda e a escura à direita.
4. **Barrado:** Lápis, trecho a trecho, com degraus de 1 px; depois as manchas.
5. **Porta e janela:** tábuas de 4, 5 e 4 px, travessas, tramela; janela com uma folha aberta de lado.
6. **Desgaste:** Lápis, um remendo por vez. A forma vem antes, as ripas depois; borda de cima escura e de baixo clara.
7. **Sombra projetada:** em camada própria, 1 cor.

Sem dither, sem contorno preto. É uma peça parada: 1 quadro, nada muda entre quadros.

## Ciclos

1. As varas em "+" pareciam ícone, o barrado ficou como um pente, os pontinhos na cal viravam ruído e o chão de teste
   mostrava padrão. Tudo corrigido.
2. A mancha de umidade ficou um triângulo simétrico e o remendo da esquerda parecia um peixe. Corrigido.
3. Conferência final: escala, cinza, espelho, repetição e paleta.
