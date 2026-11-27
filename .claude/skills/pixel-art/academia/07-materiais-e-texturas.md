# 07. Materiais e texturas

Textura em pixel art é **sugestão**, não reprodução. Poucos clusters bem colocados dizem "madeira" ou "pedra". Detalhe demais vira ruído.

## Regra geral

1. Primeiro a **forma** (luz e sombra do volume, módulo 03). Depois a textura **por cima**, respeitando a luz: textura no lado da luz usa tons claros; no lado da sombra, tons escuros.
2. Textura mais forte **perto das bordas e das quebras**; o meio da superfície mais calmo.
3. Cluster de textura segue a **direção do material** (veio da madeira, fiada da telha, rachadura da terra).

## Fichas por material (Eras)

| Material | Como sugerir | Evitar |
| --- | --- | --- |
| **Telha canal** | Colunas de "capa" (meia-cana) com luz à esquerda e sombra à direita; canal escuro entre capas; emendas desencontradas; 1–2 telhas tortas | Telhas todas iguais e alinhadas como grade |
| **Cal (parede caiada)** | Superfície clara e calma; sombra fria sob o beiral; manchas de umidade embaixo; reboco caído em 1–2 lugares mostrando a taipa (barro e varas) | Pontilhar a parede inteira |
| **Taipa / barro** | Marrom com varas cruzadas aparecendo; borda do reboco com sombra em cima e luz embaixo (espessura) | Textura de tijolo |
| **Madeira** | Tábuas de larguras diferentes; veio em linhas curtas na direção da tábua; nós em 1–2 pontos; ponta das tábuas mais escura | Linhas de veio contínuas e paralelas |
| **Pedra** | Forma facetada; topo claro, face média, base escura; 1–2 rachaduras; musgo/poeira na base | Pedra lisa como sabão |
| **Terra seca** | Manchas irregulares de tom; rachaduras poligonais aqui e ali; pedrinhas soltas como objeto | Xadrez de dither |
| **Folha (caatinga)** | Cachos pequenos, verde acinzentado; galho seco aparecendo; luz em cima à esquerda de cada cacho | Copa lisa ou uma bola só |
| **Mandacaru** | Costelas verticais (luz/base/sombra repetidas); espinhos como pixels claros raros | Espinho em todo lado |
| **Água** | 2–3 tons; reflexos horizontais curtos; espuma na margem; animação de 2–4 quadros | Gradiente com dither em xadrez |
| **Metal (sino, panela)** | Contraste alto: brilho forte pequeno + sombra escura; reflexo do ambiente | Metal com o mesmo contraste da madeira |
| **Tecido** | Dobras com sombra suave; costura e remendo como detalhe | Sombrear como metal |

## Erros que a IA costuma cometer

- Textura igual em toda a superfície, ignorando a luz.
- Textura com contraste maior que o volume (a forma some).
- Repetir o mesmo "carimbo" de detalhe várias vezes.
