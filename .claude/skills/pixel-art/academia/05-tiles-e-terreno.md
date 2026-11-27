# 05. Tiles e terreno

Tiles são produto da limitação: poucas peças pequenas que, repetidas, formam um mundo grande. **Tile é para terreno**: chão, caminho, água, margem, paredão de terra/pedra, muros longos. Objetos (casa, árvore, pote) vão no módulo 06.

## Regras do tile

1. **16×16 px**, sem exceção.
2. **Bordas que encaixam:** a borda de cima continua na de baixo, e a da esquerda na da direita. Teste repetindo 6×6.
3. **Peso visual uniforme:** distribua os detalhes pelo tile inteiro. Um detalhe forte num canto vira padrão de "bolinhas" quando repete.
4. **Variações:** 3 a 4 versões do mesmo chão, mudando só detalhes (pedrinha, rachadura, tufo). A base é igual em todas.
5. **Textura discreta.** O chão é fundo: pouco contraste, para o personagem e os objetos lerem por cima.
6. **Sem xadrez de dither.** Textura de chão vem de clusters irregulares desenhados.
7. **Pense na geologia:** pedra e terra da mesma região dividem os matizes. Uma pedra que não tem nada da cor do chão parece colada.

## Transições (autotile)

- Entre dois terrenos (terra → ocre, terra → caminho, terra → água), faça tiles de **borda** e **canto** (conjunto de 16 ou de 47 tiles, ou o "terrain" da Godot).
- A borda é **irregular** e tem **profundidade**: margem de rio com um degrau visto de frente (a "face" da margem), pedras e vegetação na linha d'água.
- Use camadas: um terreno de base e outro por cima com borda recortada. É mais fácil do que desenhar todas as combinações.

## Paredões e desníveis

- Paredão de terra ou pedra: topo visto de cima (claro), face da frente (média, com textura vertical), sombra na base.
- O topo do paredão é mais claro que a face.

## Como aplicar no Eras

- Riacho Fundo: terra (base), ocre (manchas por cima, com borda irregular), caminho batido, margem de rio com degrau e pedras, água com 2–3 tons e uma animação simples de brilho.
- Detalhes pequenos (tufos de capim seco, pedrinhas, gravetos) como **objetos** soltos por cima, não pintados no tile. Assim o chão não repete.

## Erros que a IA costuma cometer

- Tile com um detalhe grande que, repetido, vira padrão visível.
- Transição em linha reta.
- Margem de rio sem degrau (água "colada" no chão).
- Chão com contraste alto demais competindo com o personagem.
