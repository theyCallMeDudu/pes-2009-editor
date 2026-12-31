"""Leitura do índice de arquivos AFS (somente leitura).

Uso:
    python src/afs.py <arquivo.img | pasta>          resumo
    python src/afs.py <arquivo.img> --listar         primeiras 20 entradas
    python src/afs.py <arquivo.img> --listar --inicio 100 --limite 50
"""

import argparse
import struct
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

MAGICO = b"AFS\0"


class ErroAFS(ValueError):
    """O arquivo não é um AFS válido."""


@dataclass(frozen=True)
class Entrada:
    indice: int
    offset: int
    tamanho: int

    @property
    def vazia(self):
        return self.tamanho == 0


def ler_indice(caminho):
    """Devolve a lista de entradas, validando se cabem no arquivo."""
    total = Path(caminho).stat().st_size
    with open(caminho, "rb") as f:
        cabecalho = f.read(8)
        if len(cabecalho) < 8 or cabecalho[:4] != MAGICO:
            raise ErroAFS(f"{caminho}: não é AFS")
        contagem = struct.unpack("<I", cabecalho[4:])[0]
        fim_indice = 8 + contagem * 8
        if fim_indice > total:
            raise ErroAFS(f"{caminho}: índice truncado ({contagem} entradas)")
        tabela = f.read(contagem * 8)

    entradas = [
        Entrada(i, offset, tamanho)
        for i, (offset, tamanho) in enumerate(struct.iter_unpack("<II", tabela))
    ]
    for e in entradas:
        if not e.vazia and (e.offset < fim_indice or e.offset + e.tamanho > total):
            raise ErroAFS(f"{caminho}: entrada {e.indice} fora do arquivo")
    return entradas


def ler_entrada(caminho, entrada, limite=None):
    """Lê os bytes de uma entrada, ou só os primeiros `limite` bytes."""
    tamanho = entrada.tamanho if limite is None else min(limite, entrada.tamanho)
    with open(caminho, "rb") as f:
        f.seek(entrada.offset)
        return f.read(tamanho)


def identificar(inicio):
    """Nome curto do tipo, a partir dos primeiros 8 bytes da entrada."""
    if not inicio:
        return "vazia"
    if inicio[3:8] == b"WESYS":
        return "wesys-zlib" if inicio[2] == 1 else "wesys"
    return "outro"


def avisar_restantes(total, inicio, limite):
    restantes = total - (inicio + limite)
    if restantes > 0:
        print(f"... mais {restantes} (use --inicio e --limite)")


def imprimir_resumo(caminho):
    entradas = ler_indice(caminho)
    tipos = Counter(identificar(ler_entrada(caminho, e, 8)) for e in entradas)
    detalhe = ", ".join(f"{tipo} {n}" for tipo, n in tipos.most_common())
    print(f"{Path(caminho).name:<12} {len(entradas):>6} entradas  {detalhe}")


def imprimir_lista(caminho, inicio, limite):
    entradas = ler_indice(caminho)
    print(f"{'índice':>6} {'offset':>11} {'tamanho':>10}  tipo")
    for e in entradas[inicio:inicio + limite]:
        tipo = identificar(ler_entrada(caminho, e, 8))
        print(f"{e.indice:>6} {e.offset:>11} {e.tamanho:>10}  {tipo}")
    avisar_restantes(len(entradas), inicio, limite)


def natural(texto):
    valor = int(texto)
    if valor < 0:
        raise ValueError(texto)
    return valor


def main(argv=None):
    p = argparse.ArgumentParser(description="Lista as entradas de arquivos AFS.")
    p.add_argument("caminho", type=Path, help="arquivo .img ou pasta com vários")
    p.add_argument("--listar", action="store_true", help="mostra entrada por entrada")
    p.add_argument("--inicio", type=natural, default=0)
    p.add_argument("--limite", type=natural, default=20)
    args = p.parse_args(argv)

    try:
        if args.listar:
            if args.caminho.is_dir():
                p.error("--listar exige um arquivo, não uma pasta")
            imprimir_lista(args.caminho, args.inicio, args.limite)
        elif args.caminho.is_dir():
            arquivos = sorted(args.caminho.glob("*.img"))
            if not arquivos:
                p.error("nenhum .img na pasta")
            for arquivo in arquivos[args.inicio:args.inicio + args.limite]:
                imprimir_resumo(arquivo)
            avisar_restantes(len(arquivos), args.inicio, args.limite)
        else:
            imprimir_resumo(args.caminho)
    except (ErroAFS, OSError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
