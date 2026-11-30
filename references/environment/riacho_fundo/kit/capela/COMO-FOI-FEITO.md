# Capela e cruzeiro (kit do povoado)

Gerado por `riacho_fundo_kit_ref_gen/kit.py` (`python3 -B kit.py`), paleta B2, sem Lua. Camadas: `guia` (oculta, marca o apoio) → `sombra` → `base`. Um quadro (e uma tag) por variação; o **ponto de apoio** (meio da base, linha do chão) fica no mesmo pixel em todos os quadros.

- **Capela** (`env_riacho_fundo_chapel_ref`), escala meio-fundo (~50 px com a cruz, ~2,3× a casa longe). A: frontão com volutas, óculo, porta em arco, barrado anil e torre sineira à direita com coruchéu de telha. B: sem torre, sineira na empena e sacristia baixa à esquerda. Reboco caído e mancha à mão.
- **Cruzeiro** (`env_riacho_fundo_cross_ref`), para o largo. A: cruz de madeira em pedestal caiado de 2 degraus. B: cruz caiada sobre pedra solta.
- Ordem: frontão e torre (retângulo/polígono) → cornijas e oclusão → vãos → barrado → desgaste.

## Capela longe (28/11/2026)
`env_riacho_fundo_chapel_far_ref`: 24 px com a cruz, frontão e torre à direita, desenhada em texto (ASCII) e não reduzida.
Feita porque a capela de 53 px ficava da altura da Árvore na cena 08.
