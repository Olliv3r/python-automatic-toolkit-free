# Python Automation Toolkit — Free

> Ferramentas CLI em Python para Linux e Termux. Prontas para usar. Zero configuração.

---

## Ferramentas disponíveis

### `organizer.py` — Organiza arquivos por extensão

Move arquivos de uma pasta para subpastas nomeadas pela extensão.

```bash
python organizer.py ~/Downloads pdf
```

```
  relatorio.pdf → PDFs/
  manual.pdf    → PDFs/

✔ 2 arquivo(s) movido(s) para ~/Downloads/PDFs
```

**Limitações desta versão:** uma extensão por vez, sem subpastas, sem desfazer.

---

### `duplicate_scanner.py` — Detecta arquivos duplicados

Encontra arquivos com conteúdo idêntico pelo hash MD5.

```bash
python duplicate_scanner.py ~/Downloads
```

```
  Duplicata: foto_copia.jpg  →  original: foto.jpg
  Duplicata: doc_v2.pdf      →  original: doc.pdf

✖ 2 duplicata(s) encontrada(s) em 34 arquivo(s)
```

**Limitações desta versão:** não entra em subpastas, não apaga, pode travar com arquivos muito grandes.

---

### `backup.py` — Cria cópia completa de uma pasta

```bash
python backup.py ~/Projetos ~/Backups
```

```
Criando backup de: /home/user/Projetos
Destino: /home/user/Backups/Projetos_20260516_103215

✔ Backup concluído — 47 arquivo(s) copiado(s)
```

**Limitações desta versão:** sem compressão ZIP, sem excluir pastas como `node_modules`.

---

### `restore.py` — Restaura uma pasta de backup

```bash
python restore.py ~/Backups/Projetos_20260516 ~/Restaurado
```

```
Restaurando: /home/user/Backups/Projetos_20260516
Destino: /home/user/Restaurado/Projetos_20260516

✔ 47 arquivo(s) restaurado(s)
```

**Limitações desta versão:** aceita apenas pastas — não restaura arquivos `.zip` ou `.tar`.

---

### `snapshot.py` — Estado do sistema

Exibe uso de disco, memória e CPU. Requer `psutil`.

```bash
python snapshot.py
```

```
=== System Snapshot ===

Disco
  Usado:  45.2 GB
  Livre:  102.3 GB
  Total:  256.0 GB
  Uso:    18%

Memória
  Usada:  3.1 GB
  Livre:  4.7 GB
  Total:  8.0 GB
  Uso:    39%

CPU
  Uso:    12%
```

**Termux puro:** o script exibe as instruções de instalação via proot ao rodar.

**Limitações desta versão:** sem cores, sem alertas automáticos, sem histórico.

---

## Instalação

Sem instalação. Baixe o arquivo da ferramenta que quiser e rode direto:

```bash
python organizer.py ~/Downloads pdf
```

Dependências necessárias:

```bash
# Apenas para snapshot.py
pip install psutil
```

Todos os outros scripts rodam com Python puro — sem instalar nada.

---

## Requisitos

- Python 3.10+
- Linux ou Termux

---

## Versão premium

A versão free resolve o caso básico. Se você precisa de mais controle:

| Recurso | Free | Premium |
|---|:---:|:---:|
| Organizar por extensão | ✔ | ✔ |
| Organizar tudo automaticamente | ✗ | ✔ |
| Múltiplas extensões de uma vez | ✗ | ✔ |
| Entrar em subpastas (`--recursive`) | ✗ | ✔ |
| Preview sem executar (`--dry-run`) | ✗ | ✔ |
| Desfazer organização (`--undo`) | ✗ | ✔ |
| Ignorar pastas (`--exclude`) | ✗ | ✔ |
| Apagar duplicatas (`--delete`) | ✗ | ✔ |
| Hash em chunks (arquivos grandes) | ✗ | ✔ |
| Compressão ZIP no backup | ✗ | ✔ |
| Restaurar `.zip` e `.tar` | ✗ | ✔ |
| Barra de progresso em tempo real | ✗ | ✔ |
| Alertas de uso crítico no snapshot | ✗ | ✔ |
| Logs automáticos de todas as operações | ✗ | ✔ |
| 5 ferramentas integradas em um único CLI | ✗ | ✔ |

**→ [Adquirir o Python Automation Toolkit premium](https://pay.hotmart.com/T105859308X)**

---

## Licença

Uso pessoal e educacional.
