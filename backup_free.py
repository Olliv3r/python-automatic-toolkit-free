"""
backup.py — Versão gratuita
Cria uma cópia completa de uma pasta.

Uso:
    python backup.py <origem> <destino>

Exemplos:
    python backup.py ~/Projetos ~/Backups
    python backup.py ~/Documentos /mnt/externo/backup

Para compressão ZIP, exclusão de pastas, dry-run,
barra de progresso, logs automáticos e muito mais:
    → Python Automation Toolkit (versão premium)
"""

import sys
import shutil
from pathlib import Path
from datetime import datetime


def backup(origem: str, destino: str) -> None:
    origem_path  = Path(origem).expanduser().resolve()
    destino_path = Path(destino).expanduser().resolve()

    if not origem_path.exists():
        print(f"Erro: origem não encontrada — {origem_path}")
        sys.exit(1)

    if not origem_path.is_dir():
        print(f"Erro: a origem precisa ser uma pasta — {origem_path}")
        sys.exit(1)

    if destino_path == origem_path or origem_path in destino_path.parents:
        print("Erro: o destino não pode estar dentro da origem.")
        sys.exit(1)

    timestamp   = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{origem_path.name}_{timestamp}"
    backup_path = destino_path / backup_name

    destino_path.mkdir(parents=True, exist_ok=True)

    print(f"Criando backup de: {origem_path}")
    print(f"Destino: {backup_path}")

    try:
        shutil.copytree(str(origem_path), str(backup_path))
        total = len([f for f in backup_path.rglob("*") if f.is_file()])
        print(f"\n✔ Backup concluído — {total} arquivo(s) copiado(s)")
        print(f"  Salvo em: {backup_path}")
    except PermissionError as e:
        print(f"Erro: permissão negada — {e}")
        sys.exit(1)
    except OSError as e:
        print(f"Erro: {e}")
        sys.exit(1)


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python backup.py <origem> <destino>")
        print("Ex:  python backup.py ~/Projetos ~/Backups")
        sys.exit(1)

    backup(origem=sys.argv[1], destino=sys.argv[2])


if __name__ == "__main__":
    main()
