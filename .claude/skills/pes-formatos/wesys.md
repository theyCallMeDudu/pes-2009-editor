# WESYS e contêiner

Confirmado nas entradas 1 a 6 de `cv0a.img`. Inteiros uint32 little-endian.

- Cabeçalho de 16 bytes: `00 01 00 "WESYS"`, tamanho do conteúdo, tamanho descompactado (0 = sem compressão).
- Contêiner logo após o cabeçalho: número de entradas, valor 8, depois trios (offset, tamanho, offset do índice).
  Offsets contados a partir do início do contêiner.

Relatado (código do Kitserver 8): `00 01 01 "WESYS"` indica conteúdo compactado, provavelmente zlib.

Em aberto: formato das texturas dentro do contêiner.
