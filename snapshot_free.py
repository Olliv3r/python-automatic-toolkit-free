"""
snapshot.py — Versão gratuita
Exibe uso de disco, memória e CPU do sistema.

Uso:
    python snapshot.py

Requer psutil. No Termux puro (sem proot), instale via:
    pkg install proot-distro && proot-distro install ubuntu
    proot-distro login ubuntu
    pip install psutil

Para tabela colorida, alertas automáticos,
logs históricos e muito mais:
    → Python Automation Toolkit (versão premium)
"""

import sys

try:
    import psutil
except ImportError:
    print("Erro: psutil não encontrado.")
    print()
    print("No Termux puro, instale via proot:")
    print("  pkg install proot-distro")
    print("  proot-distro install ubuntu")
    print("  proot-distro login ubuntu")
    print("  pip install psutil")
    print()
    print("Todos os outros scripts funcionam sem psutil.")
    sys.exit(1)


def formatar(size: int | float) -> str:
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unidade}"
        size /= 1024
    return f"{size:.1f} PB"


def snapshot() -> None:
    disk = psutil.disk_usage("/")
    mem  = psutil.virtual_memory()

    try:
        cpu = psutil.cpu_percent(interval=1)
    except Exception:
        cpu = None

    print("=== System Snapshot ===")
    print()
    print(f"Disco")
    print(f"  Usado:  {formatar(disk.used)}")
    print(f"  Livre:  {formatar(disk.free)}")
    print(f"  Total:  {formatar(disk.total)}")
    print(f"  Uso:    {disk.percent:.0f}%")
    print()
    print(f"Memória")
    print(f"  Usada:  {formatar(mem.used)}")
    print(f"  Livre:  {formatar(mem.available)}")
    print(f"  Total:  {formatar(mem.total)}")
    print(f"  Uso:    {mem.percent:.0f}%")
    print()
    if cpu is not None:
        print(f"CPU")
        print(f"  Uso:    {cpu:.0f}%")
    else:
        print("CPU: sem acesso")


if __name__ == "__main__":
    snapshot()
