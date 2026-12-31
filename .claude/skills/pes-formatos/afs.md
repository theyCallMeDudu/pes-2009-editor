# AFS

Confirmado no jogo (exe 1.0.0.0). Inteiros uint32 little-endian.

- Início: `AFS\0`, contagem, depois um par (offset, tamanho) por entrada.
- Entrada com tamanho 0 é vazia; a entrada 0 é vazia em todos os `.img`.
- Toda entrada começa em múltiplo de 2048.
- Depois do último par há um par extra: (offset da última entrada, 0). Nenhum `.img` tem tabela de nomes.
- Todos os `.img` da pasta `img` são AFS. Os `pes09*`, sem extensão, não são.
- Contagens e tipos por arquivo: `python src/afs.py <pasta img>`.

Relatado (código do Kitserver 8): alguns AFS têm tabela de nomes, 48 bytes por item (32 de nome + 16 diversos).
