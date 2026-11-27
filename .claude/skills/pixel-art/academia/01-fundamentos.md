# 01. Fundamentos: o pixel, a linha e o cluster

## Conceitos

- **Cluster:** grupo de pixels vizinhos da mesma cor. Pixel art bom é feito de clusters com forma pensada, não de pixels soltos.
- **Pixel órfão:** pixel sozinho de uma cor, sem vizinho igual. Vira ruído e deixa a imagem confusa.
- **Jaggy:** degrau não intencional numa linha. Aparece quando a linha é desenhada "à mão livre" sem cuidar da sequência de degraus.
- **Banding:** dois clusters de tons diferentes com a mesma forma, alinhados lado a lado. Marca a grade, achata o volume e deixa borrado.
- **Anti-aliasing (AA):** pixel de cor intermediária no degrau de uma linha para suavizar. Bem usado, suaviza; mal usado, borra.

## Regras de linha

1. **Degraus em sequência regular.** Uma curva usa degraus que crescem ou diminuem de forma constante: 1-1-2-2-3-4 ou 4-3-2-1. Nunca 1-3-1-2 (isso é jaggy).
2. **Retas em ângulos "limpos":** 1:1 (diagonal), 2:1, 3:1, 1:2. Outros ângulos ficam tortos de propósito, use só em coisa orgânica.
3. **Linha de 1 px** para contorno. Linha dupla só onde o contorno precisa pesar (base do objeto, lado da sombra).
4. **Nada de "L" duplo** num canto (dois pixels no canto interno da curva): engrossa a linha. Tire o pixel do canto.

## Regras de cluster

1. **Poucos clusters grandes** comunicam mais que muitos pequenos.
2. **Sem órfãos.** Se o detalhe é necessário, aumente para um cluster de 2 ou 3 pixels; se não, tire.
3. **Forma do cluster segue a forma do objeto.** Numa telha, o cluster de luz acompanha o comprimento da telha; numa folha, o formato da folha.
4. **Varie o tamanho e o formato** dos clusters de textura. Clusters iguais repetidos viram padrão de computador.

## Anti-aliasing

- Use só em curvas e diagonais que ficam serrilhadas demais **e** sejam grandes.
- No boneco de 32 px quase não se usa AA: a forma pequena aguenta o serrilhado.
- AA para fora do contorno (contra o fundo) não funciona em sprite, porque o fundo muda. Faça AA **para dentro**.
- AA que cria faixa paralela à linha é banding. Prefira 1 ou 2 pixels de AA por degrau, não faixas.

## Como aplicar no Eras

- Telhado: linhas das telhas em 1 px, degraus regulares nas bordas curvas da capa.
- Cal e reboco: borda do reboco caído com degraus irregulares **mas** sem órfãos.
- Mandacaru: linhas verticais retas, braços em curva com degraus regulares.

## Erros que a IA costuma cometer

- Espalhar pixels de textura soltos (órfãos) para "dar detalhe".
- Contorno de retângulo perfeito em coisa natural.
- Degraus aleatórios em curvas.
- Faixas de sombra e luz com o mesmo formato, uma ao lado da outra (banding).
