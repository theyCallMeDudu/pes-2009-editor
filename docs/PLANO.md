# Plano

Stack proposta: Python 3.12 + Pillow + Tkinter, empacotado em `.exe`.

## Fase 0: base
Estrutura, regras de economia de tokens, skill técnica.

## Fase 1: escudos (linha de comando)
1. Ler o AFS e listar as entradas.
2. Exportar galeria para identificar cada posição.
3. Converter PNG (tamanho, paleta, transparência).
4. Substituir com backup; testar ida e volta byte a byte.
5. Validar no jogo com um time antes de avançar.

## Fase 2: interface por time e edição em lote
1. Cadastro de times (liga, nome, posição do escudo, ID).
2. Ligas e times com busca; abas Escudo, Nome, Uniformes, Chuteiras.
3. Importar, comparar antes e depois, aplicar ou restaurar.
4. Lote: vários times ou uma pasta, revisão dos pares, um backup e desfazer.
5. Gerar o `.exe`.

## Fase 3: nomes de times
Comparar o save antes e depois de uma mudança, estudar editores abertos, editar em lote por CSV.

## Fase 4: uniformes
Instalar e validar o Kitserver 8; montar pasta GDB, `config.txt` e `map.txt`.

## Fase 5: chuteiras
Mapear entradas e textura; substituir por pasta do Kitserver (`afs2fs`).
