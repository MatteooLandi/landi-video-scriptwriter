#!/usr/bin/env python3
"""Prepara il confronto alla cieca fra due versioni della skill.

La cartella passata contiene due sottocartelle, `prima/` e `dopo/`, con gli stessi
nomi di file (uno per brief, solo hook, body e CTA). Lo script:
- mischia le due versioni di ogni brief in A e B e scrive `da-votare.md`
- scrive chi e' A e chi e' B in `chiave.json`, da aprire solo dopo il voto
- con `--voti A,B,A` legge la chiave e dice quale versione ha vinto

I brief sono dati del cliente: la cartella sta fuori da questo repository.

Uso:
    python3 evals/prova-cieca.py <cartella>
    python3 evals/prova-cieca.py <cartella> --voti A,B,pari
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def nomi(cartella: Path) -> list[str]:
    prima = sorted(p.name for p in (cartella / "prima").glob("*.md"))
    dopo = sorted(p.name for p in (cartella / "dopo").glob("*.md"))
    if not prima or prima != dopo:
        sys.exit(f"File diversi fra prima/ e dopo/: {prima} e {dopo}")
    return prima


def prepara(cartella: Path) -> None:
    chiave_file = cartella / "chiave.json"
    if chiave_file.exists():
        sys.exit("chiave.json esiste gia': le versioni sono gia' mischiate.")
    rng = random.SystemRandom()
    chiave, righe = {}, ["# Script da confrontare", ""]
    for n, nome in enumerate(nomi(cartella), 1):
        ordine = ["prima", "dopo"]
        rng.shuffle(ordine)
        chiave[nome] = dict(zip("AB", ordine))
        righe += [f"## Brief {n}, {Path(nome).stem}", ""]
        for lettera, versione in zip("AB", ordine):
            testo = (cartella / versione / nome).read_text(encoding="utf-8").strip()
            righe += [f"### Versione {lettera}", "", testo, ""]
    chiave_file.write_text(json.dumps(chiave, indent=2), encoding="utf-8")
    (cartella / "da-votare.md").write_text("\n".join(righe), encoding="utf-8")
    print(f"{len(chiave)} brief mischiati in {cartella / 'da-votare.md'}")


def conta(cartella: Path, voti: list[str]) -> None:
    chiave = json.loads((cartella / "chiave.json").read_text(encoding="utf-8"))
    if len(voti) != len(chiave):
        sys.exit(f"Servono {len(chiave)} voti, ne ho letti {len(voti)}.")
    totale = {"prima": 0, "dopo": 0, "pari": 0}
    for (nome, mappa), voto in zip(chiave.items(), voti):
        esito = "pari" if voto.lower() == "pari" else mappa.get(voto.upper())
        if esito is None:
            sys.exit(f"Voto non valido: {voto}. Usa A, B o pari.")
        totale[esito] += 1
        print(f"{nome}: {voto} = {esito}")
    print(json.dumps(totale))


def main() -> None:
    ap = argparse.ArgumentParser(description="Confronto alla cieca fra due versioni della skill")
    ap.add_argument("cartella", type=Path)
    ap.add_argument("--voti", help="un voto per brief, in ordine: A, B o pari")
    a = ap.parse_args()
    cartella = a.cartella.resolve()
    if cartella == REPO or REPO in cartella.parents:
        sys.exit("La cartella dei brief deve stare fuori dal repository della skill.")
    if a.voti:
        conta(cartella, [v.strip() for v in a.voti.split(",")])
    else:
        prepara(cartella)


if __name__ == "__main__":
    main()
