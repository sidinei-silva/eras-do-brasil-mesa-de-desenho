# Casa de taipa e cal (Riacho Fundo): como foi feito

Uma peça, não cena. Quadro de 80×80 = **5×5 tiles de 16 px**, com a casa no canto de cima à esquerda (telhado começa
em x=0, y=0) para quebrar no TileMap. Paleta: `references/palettes/eras-sertao_b_ref.gpl` (11 cores usadas, nenhuma de
fora). Gerado por script (`env_house_taipa_ref_gen/build.py`, Python sem dependências, escreve o `.aseprite` direto,
sem Lua). Rodar: `cd env_house_taipa_ref_gen && python3 build.py`.

Alvo de traço: `references/style/anokolisa_deserto/16.png` (topo + frente, cachos, sombra no chão) e
`references/style/sanctumpixel_deserto/16.png` (objeto de cenário sem contorno preto; a borda é o tom mais escuro da
própria rampa). Só estudo, nenhum pixel copiado.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `env_riacho_fundo_house_taipa_ref.aseprite` | camadas, paleta B embutida |
| `env_riacho_fundo_house_taipa_ref.png` | 80×80, tamanho real, fundo transparente (com a sombra no chão) |
| `..._preview_x8.png` | prévia ×8 sobre o ocre do chão |
| `..._tiles_x4.png` | os 25 tiles separados pela grade (×4) |
| `..._scale_x3.png` | casa e boneco base de 32 px na mesma linha de chão, ×3 (= tela de 1080p) |
| `..._vs_v0_x3.png` | à esquerda a casa da v0 (recorte da cena B), à direita a nova, as duas ×3 com o boneco |

## Medidas

Telhado 77 px de largura (≈5 tiles), parede 68 px; casa com ~65 px de altura (4 tiles), sendo ~38 de telhado e ~27 de
parede. Porta 12×23, janela 11×10. Boneco: 32 px.

## Camadas (de baixo para cima)

`guia` (grade de 16 px, oculta) → `sombra_chao` (1 cor, `#7C5A3A`) → `silhueta` (oculta) → `base` (cor chapada por
material: telha, cal, madeira, barro) → `sombra` → `luz` → `detalhe` (telha torta, telha nova, telha faltando, caco,
reboco caído, rachadura, manchas, tramela).

## À mão, eu faria assim

1. **Silhueta** com Retângulo e Lápis: telhado mais alto que a parede (é visto de cima), beiral cedendo 1–2 px no
   meio, cumeeira afundada no meio e um capote levantado.
2. **Telha canal** com Lápis, uma coluna por vez: capa de 3 px (luz quente na esquerda, base, sombra na direita) e
   canal de 1–2 px na sombra da capa. Emendas a cada 8 px, desencontradas entre colunas. Larguras de 4 e 5 px
   misturadas. Brilho `#D8B67A` só no começo de algumas capas, sumindo para a direita (longe da luz).
3. **Beiral**: boca escura em cada capa; na cal, 2 linhas de sombra fria (`#7B7880`, `#B3ACA2`) e uma terceira só
   debaixo das capas.
4. **Parede**: cal chapada, quina esquerda com luz (`#F0E2B6`), quina direita na sombra. Barrado de barro com borda
   ondulada e escorridos (eco da cheia).
5. **Reboco caído**: Lápis. Dentro, barro com varas; borda de cima/esquerda escura (o reboco faz sombra), borda de
   baixo/direita clara (a espessura do reboco pega luz).
6. **Porta e janela**: tábuas de larguras diferentes, uma mais curta, travessas; janela com uma folha fechada e outra
   aberta (vista de lado) fazendo sombra na cal.
7. **Sombra no chão**: camada própria, 1 cor. Sol alto: curta, encosta na base, à direita e 2 linhas embaixo.

Sem dither, sem contorno preto. Nada muda entre quadros (peça parada, 1 quadro).
