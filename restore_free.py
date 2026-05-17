"""
restore.py — Versão gratuita
Restaura uma pasta de backup para um destino.

Uso:
    python restore.py <backup> <destino>

Exemplos:
    python restore.py ~/Backups/projeto_20260516 ~/Restaurado
    python restore.py ~/Backups/projeto_20260516 .

Para restaurar arquivos comprimidos (ZIP, TAR),
verificação de integridade, confirmação antes de
sobrescrever, logs automáticos e muito mais:
    → Python Automation Toolkit (versão premium)
"""

import sys
import shutil
from pathlib import Path


def restore(backup: str, destino: str) -> None:
    backup_path  = Path(backup).expanduser().resolve()
    destino_path = Path(destino).expanduser().resolve()

    if not backup_path.exists():
        print(f"Erro: backup não encontrado — {backup_path}")
        sys.exit(1)

    if not backup_path.is_dir():
        print(f"Erro: esta versão aceita apenas pastas de backup.")
        print(f"Para restaurar arquivos .zip ou .tar use a versão premium.")
        sys.exit(1)

    arquivos = [f for f in backup_path.rglob("*") if f.is_file()]

    if not arquivos:
        print(f"Erro: o backup está vazio — {backup_path}")
        sys.exit(1)

    restore_path = destino_path / backup_path.name
    destino_path.mkdir(parents=True, exist_ok=True)
    restore_path.mkdir(parents=True, exist_ok=True)

    print(f"Restaurando: {backup_path}")
    print(f"Destino: {restore_path}")

    restaurados = 0
    erros = 0

    for arquivo in arquivos:
        relativo    = arquivo.relative_to(backup_path)
        destino_arq = restore_path / relativo
        try:
            destino_arq.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(arquivo), str(destino_arq))
            restaurados += 1
        except PermissionError:
            print(f"  Ignorado (permissão negada): {arquivo.name}")
            erros += 1
        except OSError as e:
            print(f"  Ignorado ({e}): {arquivo.name}")
            erros += 1

    print(f"\n✔ {restaurados} arquivo(s) restaurado(s)")
    print(f"  Salvo em: {restore_path}")

    if erros:
        print(f"  {erros} arquivo(s) ignorado(s) por erro")


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python restore.py <backup> <destino>")
        print("Ex:  python restore.py ~/Backups/projeto_20260516 ~/Restaurado")
        sys.exit(1)

    restore(backup=sys.argv[1], destino=sys.argv[2])


if __name__ == "__main__":
    main()
