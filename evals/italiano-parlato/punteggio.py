#!/usr/bin/env python3
"""Conta quante frasi sbagliate segnala un controllo e quante buone segnala per errore.

Uso:
    python3 punteggio.py segnalate.txt      # un Module per riga, es. "Body 2"
    python3 punteggio.py --linter           # usa scripts/voice-lint.py

Le righe giuste e sbagliate stanno in attese.json: chi giudica la bozza non lo legge.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
GRUPPI = {"nuova": "Sbagliate mai viste", "correzione": "Sbagliate da correzioni gia' scritte",
          "buona": "Buone segnalate per errore"}


def dal_linter():
    bozza = QUI / "bozza.md"
    out = subprocess.run([sys.executable, str(QUI.parents[1] / "scripts" / "voice-lint.py"), str(bozza)],
                         capture_output=True, text=True).stdout
    righe = bozza.read_text(encoding="utf-8").splitlines()
    trovate = set()
    for n in re.findall(r"^\s+L(\d+) \[", out, re.M):
        m = re.match(r"\| (Body \d+) \|", righe[int(n) - 1])
        if m:
            trovate.add(m.group(1))
    return trovate


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    attese = json.loads((QUI / "attese.json").read_text(encoding="utf-8"))
    if argv[1] == "--linter":
        trovate = dal_linter()
    else:
        trovate = set(re.findall(r"Body \d+", Path(argv[1]).read_text(encoding="utf-8")))
    for gruppo, titolo in GRUPPI.items():
        righe = [k for k, v in attese.items() if v["gruppo"] == gruppo]
        prese = [k for k in righe if k in trovate]
        print(f"{titolo}: {len(prese)} su {len(righe)}")
        da_mostrare = prese if gruppo == "buona" else [k for k in righe if k not in trovate]
        for k in da_mostrare:
            print(f"  {k}: {attese[k]['frase']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
