"""
organizer.py — Versão gratuita
Organiza arquivos de uma pasta por extensão.

Uso:
    python organizer.py <pasta> <extensao>

Exemplos:
    python organizer.py ~/Downloads pdf
    python organizer.py ~/Downloads mp3

Para organizar múltiplos tipos, modo automático, desfazer,
dry-run, progresso em tempo real e muito mais:
    → Python Automation Toolkit (versão premium)
"""

import sys
import shutil
from pathlib import Path


def organizar(pasta: str, ext: str) -> None:
    pasta_path = Path(pasta).expanduser().resolve()

    if not pasta_path.exists():
        print(f"Erro: pasta não encontrada — {pasta_path}")
        sys.exit(1)

    if not pasta_path.is_dir():
        print(f"Erro: o caminho informado não é uma pasta — {pasta_path}")
        sys.exit(1)

    ext = ext.strip().lstrip(".").lower()

    if not ext:
        print("Erro: extensão inválida.")
        sys.exit(1)

    arquivos = [
        f for f in pasta_path.glob(f"*.{ext}")
        if f.is_file() and not f.name.startswith(".")
    ]

    if not arquivos:
        print(f"Nenhum arquivo .{ext} encontrado em: {pasta_path}")
        return

    destino = pasta_path / f"{ext.upper()}s"
    destino.mkdir(exist_ok=True)

    movidos = 0
    for arquivo in arquivos:
        destino_arquivo = destino / arquivo.name
        if destino_arquivo.exists():
            print(f"  Ignorado (já existe): {arquivo.name}")
            continue
        shutil.move(str(arquivo), str(destino_arquivo))
        movidos += 1
        print(f"  {arquivo.name} → {destino.name}/")

    print(f"\n✔ {movidos} arquivo(s) movido(s) para {destino}")


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python organizer.py <pasta> <extensao>")
        print("Ex:  python organizer.py ~/Downloads pdf")
        sys.exit(1)

    organizar(pasta=sys.argv[1], ext=sys.argv[2])


if __name__ == "__main__":
    main()
