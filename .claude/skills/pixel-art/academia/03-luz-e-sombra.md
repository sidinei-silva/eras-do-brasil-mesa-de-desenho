# 03. Luz e sombra

Pixel art tende a ficar chapado se a luz não for tratada com cuidado. Este é o módulo mais importante.

## Vocabulário

| Termo | O que é | No pixel art |
| --- | --- | --- |
| **Fonte de luz** | De onde a luz vem | No Eras: **cima à esquerda**, sempre |
| **Luz (highlight)** | Parte que recebe luz direta | Cor clara da rampa, nas faces viradas para a luz |
| **Base (midtone)** | A cor do material | Maior área |
| **Sombra própria (form shadow)** | Parte do objeto que não recebe luz | Faces viradas para baixo e para a direita |
| **Sombra projetada (cast shadow)** | Sombra que o objeto joga no chão ou em outro objeto | Camada própria, no chão, para a direita e para baixo |
| **Oclusão (ambient occlusion)** | Escurecimento onde duas superfícies se encontram | Linha escura de 1 px onde o objeto toca o chão, sob o beiral, nos cantos |
| **Luz refletida** | Luz que volta do chão para a parte de baixo do objeto | 1 tom levemente mais claro na base da sombra própria (pouco, opcional) |
| **Borda de luz (rim)** | Contorno claro do lado da luz | 1 px de luz nas bordas viradas para cima/esquerda |

## Regras

1. **Defina a luz antes de sombrear.** Pense no objeto como volume 3D, não como forma plana.
2. **Nunca pillow shading:** sombra "em volta" da forma, sem direção de luz, é o erro mais comum. A sombra fica do lado oposto à luz.
3. **Faces do top-down:**
   - **Topo** (telhado, tampo, chão): mais claro, recebe o sol.
   - **Frente** (parede, tronco, face de pedra): tom médio.
   - **Lado direito e parte de baixo:** mais escuros.
4. **Sombra projetada:**
   - Sai da base do objeto, do lado oposto à luz (no Eras: para a direita e para baixo).
   - Tem **a forma do objeto** projetada, não um retângulo.
   - É **mais escura perto do objeto** e pode clarear longe dele.
   - Com sol alto (meio-dia do sertão), é **curta**. À noite, a luz da lamparina/fogueira cria sombras pela engine, não desenhadas.
   - Cor: um tom do chão mais escuro e **mais frio**, nunca preto.
5. **Oclusão em todo encontro:** base da parede com o chão, sob o beiral do telhado, entre as telhas, atrás do pote encostado na parede.
6. **Número de tons por tamanho:** peças pequenas (até 16 px) com 2 ou 3 tons; peças médias (32–64 px) com 3 ou 4; grandes com até 5.
7. **Luz forte = sombras duras.** No sertão ao meio-dia, a transição entre luz e sombra é seca (pouco meio-tom).

## Receita para objetos comuns

- **Caixa/casa:** topo claro, frente média, lado direito escuro, sombra projetada à direita e embaixo, oclusão na base.
- **Cilindro (pote, tronco, mandacaru):** luz numa faixa vertical à esquerda do centro, base no meio, sombra à direita; borda direita com o tom mais escuro.
- **Esfera (copa de árvore, pedra redonda):** luz no quadrante de cima à esquerda, sombra embaixo à direita; desenhe a copa em **vários "cachos" esféricos**, cada um com sua luz e sombra.

## Como aplicar no Eras

- O sol do sertão é alto e forte: contraste alto entre luz e sombra, sombras projetadas curtas.
- Luz quente (creme/ocre), sombra fria (cinza-azulado, marrom-frio).
- Luzes de lamparina e fogueira são feitas na Godot (Light2D), não pintadas no sprite.

## Erros que a IA costuma cometer

- Sombra igual em todos os lados (pillow).
- Esquecer a oclusão sob o beiral e na base.
- Sombra projetada retangular, preta ou na direção errada.
- Copa de árvore sombreada como um bloco único, sem cachos.
