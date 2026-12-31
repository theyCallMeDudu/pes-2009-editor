"""Testes com AFS sintético; não dependem do jogo."""

import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import afs

WESYS = b"\x00\x01\x00WESYS" + bytes(8)
COMPACTADO = b"\x00\x01\x01WESYS" + bytes(8)


def montar(pares, dados=b""):
    indice = b"".join(struct.pack("<II", *par) for par in pares)
    return b"AFS\0" + struct.pack("<I", len(pares)) + indice + dados


class TestAFS(unittest.TestCase):
    def gravar(self, conteudo):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        caminho = Path(pasta.name) / "teste.img"
        caminho.write_bytes(conteudo)
        return caminho

    def test_le_entradas_e_conteudo(self):
        caminho = self.gravar(
            montar([(32, 0), (32, 16), (48, 16)], WESYS + COMPACTADO)
        )
        entradas = afs.ler_indice(caminho)
        self.assertEqual([e.vazia for e in entradas], [True, False, False])
        self.assertEqual(afs.ler_entrada(caminho, entradas[1]), WESYS)
        self.assertEqual(afs.ler_entrada(caminho, entradas[2], 4), COMPACTADO[:4])

    def test_identifica_tipos(self):
        self.assertEqual(afs.identificar(b""), "vazia")
        self.assertEqual(afs.identificar(WESYS[:8]), "wesys")
        self.assertEqual(afs.identificar(COMPACTADO[:8]), "wesys-zlib")
        self.assertEqual(afs.identificar(b"AIXF\0\0\0\0"), "outro")

    def test_rejeita_arquivos_invalidos(self):
        casos = {
            "vazio": b"",
            "mágico errado": b"XXXX" + bytes(12),
            "índice truncado": b"AFS\0" + struct.pack("<I", 100),
            "entrada além do fim": montar([(16, 99)]),
            "entrada sobre o índice": montar([(0, 8)]),
        }
        for nome, conteudo in casos.items():
            with self.subTest(nome), self.assertRaises(afs.ErroAFS):
                afs.ler_indice(self.gravar(conteudo))


if __name__ == "__main__":
    unittest.main()
