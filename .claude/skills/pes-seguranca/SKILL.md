---
name: pes-seguranca
description: Usar antes de gravar em arquivo do jogo ou de abrir mods, patches e uniformes baixados.
---

## Gravar no jogo
1. Copiar o original para `backups/` e conferir o hash da cópia.
2. Testar a gravação em uma cópia, nunca direto no jogo.
3. Testar a restauração: o arquivo restaurado deve ter o hash original.
4. Só então gravar no jogo, com autorização do usuário.

## Mods baixados
- Listar e inspecionar sem executar. Pacote de uniformes só precisa de PNG e TXT.
- Suspeitar de `.exe` inesperado, tamanho sem sentido e site de "mirror".
- Kitserver de verdade tem `kload.dll` e pasta `GDB`.
- Malware já visto: `kitserver-812.7z` do Mirrored.to (zip de 746 MB com app Ren'Py).
