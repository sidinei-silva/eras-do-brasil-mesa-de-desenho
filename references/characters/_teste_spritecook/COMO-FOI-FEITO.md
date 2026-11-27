# Teste SpriteCook: boneco base (só experimento)

- **Gerar**: 1 job no SpriteCook, 2 variações (o plano free limita a 2 por job), 24 créditos. A sheet v4 foi enviada
  como `reference_asset_id`. Modelo `gemini-nano-banana-2.1`, pixel, 64×64, sem smart crop. IDs em `spritecook-assets.json`.
- **Converter**: `gen/build.py` troca cada cor pela mais próxima da B2 (distância RGB simples, sem dither) e salva o
  `_b2.png` ao lado da bruta, em `raw/`. Só usa a stdlib. `png.py` e `wpng.py` são cópias dos helpers da v4.
- **Comparar**: `char_sertanejo_sc_tests_x3.png` (v4 | bruta A | A na B2 | silhueta | cinza) e
  `char_sertanejo_sc_door_x3.png` (A na B2 na porta da casa de taipa v3, com a v4 ao lado para dar a escala).
- Rodar: `cd gen && python3 -B build.py`.

Sem `.aseprite` nem camadas: a saída do SpriteCook é uma imagem achatada, então separar por slot seria trabalho manual.
