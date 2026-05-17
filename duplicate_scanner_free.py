"""
duplicate_scanner.py — Versão gratuita
Detecta arquivos duplicados em uma pasta por hash MD5.

Uso:
    python duplicate_scanner.py <pasta>

Exemplos:
    python duplicate_scanner.py ~/Downloads
    python duplicate_scanner.py ~/Fotos

Para busca recursiva, apagar duplicatas automaticamente,
barra de progresso, relatório de espaço desperdiçado,
logs e muito mais:
    → Python Automation Toolkit (versão premium)
"""

import sys
from hashlib import md5
from pathlib import Path


def calcular_hash(arquivo: Path) -> str | None:
    try:
        return md5(arquivo.read_bytes()).hexdigest()
    except (PermissionError, OSError):
        return None


def escanear(pasta: str) -> None:
    pasta_path = Path(pasta).expanduser().resolve()

    if not pasta_path.exists():
        print(f"Erro: pasta não encontrada — {pasta_path}")
        sys.exit(1)

    if not pasta_path.is_dir():
        print(f"Erro: o caminho informado não é uma pasta — {pasta_path}")
        sys.exit(1)

    arquivos = [
        f for f in pasta_path.glob("*")
        if f.is_file() and not f.name.startswith(".")
    ]

    if not arquivos:
        print(f"Nenhum arquivo encontrado em: {pasta_path}")
        return

    hashes: dict[str, Path] = {}
    duplicatas = 0

    for arquivo in arquivos:
        h = calcular_hash(arquivo)
        if h is None:
            print(f"  Ignorado (sem acesso): {arquivo.name}")
            continue

        if h in hashes:
            print(f"  Duplicata: {arquivo.name}  →  original: {hashes[h].name}")
            duplicatas += 1
        else:
            hashes[h] = arquivo

    print()
    if duplicatas:
        print(f"✖ {duplicatas} duplicata(s) encontrada(s) em {len(arquivos)} arquivo(s)")
    else:
        print(f"✔ Nenhum duplicado encontrado em {len(arquivos)} arquivo(s)")


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python duplicate_scanner.py <pasta>")
        print("Ex:  python duplicate_scanner.py ~/Downloads")
        sys.exit(1)

    escanear(pasta=sys.argv[1])


if __name__ == "__main__":
    main()
