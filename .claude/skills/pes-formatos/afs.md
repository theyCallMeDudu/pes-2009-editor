# AFS

Confirmado no jogo (exe 1.0.0.0). Inteiros uint32 little-endian.

- Início: `AFS\0`, contagem, depois um par (offset, tamanho) por entrada.
- Entrada com tamanho 0 é vazia (ex.: entrada 0 de `cv0a.img`).
- Todos os `.img` da pasta `img` são AFS. Contagens: `cv0a` 7, `cv06` 8347.

Relatado (código do Kitserver 8): alguns AFS têm tabela de nomes, 48 bytes por item (32 de nome + 16 diversos).
`cv0a.img` não tem.
