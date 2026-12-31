# GDB de uniformes

Confirmado no exemplo `Russia/pa`:

- `kit.png` 1024x512 e `numbers-back.png` 512x256: paleta de 8 bits.
- `font.png` 256x64, `numbers-front.png` e `numbers-shorts.png` 256x128: paleta de 4 bits.
- `config.txt`: `collar`, `model`, `name.location`, `name.shape`, `main.color`, `shirt.number.location`,
  `shorts.color`, `shorts.number.location`.

Relatado (manual):

- `GDB/uni/map.txt` liga o ID do time à pasta (ex.: `21,"National\Russia"`).
- Por time: `pa`, `pb` (linha), `ga`, `gb` (goleiro), cada pasta com `config.txt` UTF-8.
- IDs dos times mudam conforme a atualização da Konami esteja instalada ou não.
- `afs2fs` substitui itens por arquivos soltos, sem alterar o `.img`.
