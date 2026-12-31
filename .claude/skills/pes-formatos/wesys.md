# WESYS e contêiner

Confirmado nas entradas 1 a 6 de `cv0a.img`. Inteiros uint32 little-endian.

- Cabeçalho de 16 bytes: `00 01 00 "WESYS"`, tamanho do conteúdo, tamanho descompactado (0 = sem compressão).
- Contêiner logo após o cabeçalho: número de entradas, valor 8, depois trios (offset, tamanho, offset do índice).
  Offsets contados a partir do início do contêiner.

Confirmado em amostras de `cv01`, `cv04`, `cv06` e `rv0c_e`:

- Terceiro byte 1 (`00 01 01 "WESYS"`) = conteúdo em zlib logo após o cabeçalho; o tamanho descompactado bate.
- Sobram de 1 a 14 bytes na entrada depois do fluxo zlib.
- Os dois primeiros bytes variam: `00 00 01` em `cv06`, `00 09 00` em `cv0b`. Significado em aberto.

Em aberto: formato das texturas dentro do contêiner.
