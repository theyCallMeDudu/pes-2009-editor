# AFS e escudos

## Confirmado (lido nos arquivos de uma instalação, exe 1.0.0.0)
- AFS: magic `AFS\0`, uint32 com a contagem, depois pares (offset, tamanho) uint32 little-endian.
- `img/cv0a.img`: 7 entradas, a entrada 0 com tamanho 0.
- Entradas 1 e 6 começam com `00 01 00 "WESYS"` e um uint32 com tamanho do conteúdo (16 bytes de cabeçalho).
  O conteúdo parece ser um contêiner sem compressão (contagem, tamanho de cabeçalho, offsets). A validar.

## Relatado
- Escudos de clubes e seleções: 128x128 e 64x64, 8 bits (paleta).
  Fonte: https://pespatchs.com/2009/02/pes-2009-editing-how-does-it-work.html

## Entrada esperada do usuário
PNG RGBA com altura 128 e largura até 128: centralizar em 128x128, gerar 64x64, reduzir cores.
