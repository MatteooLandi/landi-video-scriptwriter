#!/usr/bin/env python3
"""hook-lint: verifica meccanica delle regole hook (references/01-hook-system.md).

Gate 2 della catena di review (references/07-review-gates.md). Gira dopo il
format-lint (ha bisogno che le tabelle siano formattate correttamente).

Check duri (finding):
- Numero hook base ≠ 3 (default)
- Testo on-screen mancante in Note per Editor
- Testo on-screen copiato dal parlato (similarity > 0.9), salvo un commento letto ad alta voce
- Testo on-screen fuori range 1-14 parole, salvo un commento letto ad alta voce
- Brand/prodotto nel parlato hook (regola "primi 3s non pubblicità")
- Riga extra con nome fuori schema (`HookN_etichetta (per editor)`,
  `HookN_etichetta_short`)

Check soft (warning):
- Meno di 2 hook corti `_short` (batteria 3 + 2)
- Diversità hook (Jaccard > 0.6 su parole ≥ 4 lettere)
- Segnali audience assenti (euristica)
- Prime 3 parole da throat-clearing (solo hook da narratore ed educational;
  il format si legge dalla riga 'Format:', se manca il warning resta con nota)

Uso:
    python3 hook-lint.py DRAFT_FILE [BRAND_ROOT]

BRAND_ROOT default: cartella del file. Cerca _manifest.md per brand+prodotti.
Exit 0 solo warning, 1 finding.
"""
import os
import re
import sys

THROAT_CLEARING_OPENERS = {
    "allora", "quindi", "insomma", "beh", "ecco", "senti", "cioe'", "cioe",
}

# Il warning vale per hook da narratore ed educational. Non vale per dialogo
# comico o tra amici, ne' per ads in cui una persona si sfoga o racconta online.
# [dichiarato: Matteo, 2026-10-14]
THROAT_WARNING_FORMATS = ("narrator", "narratore", "educational", "vsl")

FORMAT_LINE = re.compile(
    r"^[\s>*_#|-]*format(?:o)?\s*(?:[:*]+|\|)\s*(.+?)[\s|*]*$", re.I)


def detect_format(text):
    """Legge il format dalla riga 'Format:' dell'intestazione (prime 40 righe)."""
    for line in text.splitlines()[:40]:
        m = FORMAT_LINE.match(line)
        if m:
            return m.group(1).lower()
    return ""


def load_brand_names(brand_root):
    """Legge _manifest.md e ritorna set di nomi brand+prodotti (lower)."""
    names = set()
    manifest = os.path.join(brand_root, "brand-context", "_manifest.md")
    if not os.path.exists(manifest):
        # prova senza brand-context/
        manifest = os.path.join(brand_root, "_manifest.md")
    if not os.path.exists(manifest):
        return names
    try:
        with open(manifest, encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^\s*-\s*Brand:\s*(.+?)\s*$", line, re.I)
                if m:
                    val = m.group(1).strip().strip("{}").lower()
                    if val and val != "nome brand":
                        names.add(val)
                m = re.match(r"^\s*-\s*Prodotti:\s*(.+?)\s*$", line, re.I)
                if m:
                    parts = re.split(r"[,;]", m.group(1))
                    for p in parts:
                        v = p.strip().strip("{}").lower()
                        if v and not v.startswith("prodotto-"):
                            names.add(v)
    except OSError:
        pass
    return {n for n in names if len(n) > 2}


def parse_hooks_table(text):
    """Trova la Tabella 1 (Hooks) e ritorna (start_lineno, header, [rows])."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        h = line.strip().strip("|").strip()
        if re.match(
                r"^\s*Module\s*\|\s*Cosa devi dire\s*\|\s*Cosa far vedere",
                h):
            if i + 1 < len(lines) and re.match(
                    r"^\s*\|?\s*:?-+", lines[i + 1]):
                rows = []
                j = i + 2
                while j < len(lines) and lines[j].strip().count("|") >= 2 \
                        and not lines[j].strip().startswith("#"):
                    rows.append(lines[j])
                    j += 1
                return i + 1, line, rows
    return None


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def words(s):
    return re.findall(r"[a-zà-ù][a-zà-ù'-]{3,}", s.lower())


def jaccard(a, b):
    sa, sb = set(a), set(b)
    if not sa and not sb:
        return 0.0
    return len(sa & sb) / max(1, len(sa | sb))


def similarity_ratio(a, b):
    """Similarity semplice: |intersect| / |min|."""
    sa, sb = set(a), set(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / min(len(sa), len(sb))


def extract_onscreen(note_cell):
    """Trova il testo dopo 'Testo on-screen:' in una cella note editor."""
    # Il testo on-screen finisce alla prima riga o al primo <br> dopo la
    # dicitura: le istruzioni che seguono nella stessa cella non lo allungano.
    m = re.search(r"testo on-screen[^:]*:\s*(.+?)(?:<br\s*/?>|\n|$|\|)",
                  note_cell, re.I | re.S)
    if not m:
        return None
    text = m.group(1).strip().strip('"').strip('"').strip('"').strip("'")
    # Rimuovi eventuali code tra parentesi tonde tipo (IG response)
    text = re.sub(r"\(.*?\)", "", text).strip()
    return text


def load_overrides(text):
    """Righe `Override: hook: <motivo>` (07-review-gates.md, Override manuale)."""
    return [m.group(1).strip() for m in re.finditer(
        r"^\s*Override:\s*hook:\s*(.+)$", text, re.I | re.M)]


def main(argv):
    if len(argv) < 2:
        print("usage: hook-lint.py DRAFT_FILE [BRAND_ROOT]")
        return 2
    draft = argv[1]
    brand_root = argv[2] if len(argv) > 2 else os.path.dirname(
        os.path.abspath(draft))
    with open(draft, encoding="utf-8") as f:
        text = f.read()

    findings = []
    warnings = []
    brand_names = load_brand_names(brand_root)
    doc_format = detect_format(text)

    parsed = parse_hooks_table(text)
    if not parsed:
        findings.append((0, "Tabella 1 (Hooks) non trovata"))
        _report(findings, warnings)
        return 1

    start, header, rows = parsed

    hook_base = []   # (row_lineno, module, said, shown, note, onscreen)
    hook_extra = []  # righe (per editor)
    for i, row in enumerate(rows, 1):
        cs = cells(row)
        if len(cs) < 4:
            continue
        module, said, shown, note = cs[0], cs[1], cs[2], cs[3]
        onscreen = extract_onscreen(note)
        entry = (start + 1 + i, module, said, shown, note, onscreen)
        if ("(per editor)" in module.lower()
                or re.search(r"_short$", module.strip(), re.I)):
            hook_extra.append(entry)
        else:
            hook_base.append(entry)

    # Numero hook base
    if len(hook_base) != 3:
        findings.append((
            start,
            f"hook base = {len(hook_base)}, atteso 3 (default). "
            f"Se voluto diverso, specificare nella richiesta"
        ))

    # Batteria 3 + 2: due hook corti `_short` con parlato proprio.
    # [dichiarato: Matteo, 2026-12-02] solo warning, non blocca.
    short_rows = [e for e in hook_extra
                  if re.search(r"_short$", e[1].strip(), re.I)]
    if len(short_rows) < 2:
        warnings.append((
            start,
            f"hook corti `_short` = {len(short_rows)}, attesi 2 "
            f"(batteria 3 + 2, 01-hook-system.md sez. 5)"
        ))

    # Check ogni hook base
    for lineno, module, said, shown, note, onscreen in hook_base:
        # Testo on-screen presente?
        if onscreen is None:
            findings.append((
                lineno,
                f"{module}: 'Testo on-screen:' mancante in Note per Editor "
                f"(obbligatorio per ogni hook)"
            ))
        else:
            # Il commento di un utente letto ad alta voce sta anche a schermo:
            # li' le parole coincidono per forza e il limite di lunghezza non vale
            # (01-hook-system.md sez. 4).
            letto = (re.search(r"legge il commento", said, re.I)
                     and re.search(r"on-screen\s*\((?:IG|TikTok) response\)", note, re.I))
            # Lunghezza 1-14 parole
            wc = len(onscreen.split())
            if wc < 1:
                findings.append((
                    lineno,
                    f"{module}: testo on-screen vuoto"
                ))
            elif wc > 14 and not letto:
                findings.append((
                    lineno,
                    f"{module}: testo on-screen {wc} parole, atteso 1-14"
                ))
            # Similarity con parlato
            said_w = words(said)
            onscreen_w = words(onscreen)
            if said_w and onscreen_w and not letto:
                sim = similarity_ratio(said_w, onscreen_w)
                if sim > 0.9:
                    findings.append((
                        lineno,
                        f"{module}: testo on-screen ~identico al parlato "
                        f"(similarity {sim:.2f}) — deve essere diverso"
                    ))
        # Brand/prodotto nei primi 3s (parlato hook)
        said_low = said.lower()
        hit = next((n for n in brand_names if n in said_low), None)
        if hit:
            findings.append((
                lineno,
                f"{module}: nome brand/prodotto '{hit}' nel parlato hook — "
                f"regola 'primi 3s non pubblicità' (01-hook-system.md § 5)"
            ))
        # Throat-clearing opener
        first_word = re.match(r"[\"'\"]*([a-zà-ù']+)", said_low)
        if first_word and first_word.group(1) in THROAT_CLEARING_OPENERS:
            scoped_out = bool(doc_format) and not any(
                k in doc_format for k in THROAT_WARNING_FORMATS)
            if not scoped_out:
                nota = "" if doc_format else (
                    " (formato non dichiarato: non vale per dialogo comico o "
                    "tra amici, ne' per ads di sfogo o racconto online)")
                warnings.append((
                    lineno,
                    f"{module}: apertura con '{first_word.group(1)}', "
                    f"throat-clearing, la prima parola è la più cara{nota}"
                ))

    # Testo on-screen identico tra hook base: ogni variante ne porta uno diverso
    # [dichiarato: Matteo, 2026-11-19]
    seen_onscreen = {}
    for lineno, module, said, shown, note, onscreen in hook_base:
        if not onscreen:
            continue
        key = " ".join(words(onscreen))
        if not key:
            continue
        if key in seen_onscreen:
            warnings.append((
                lineno,
                f"{seen_onscreen[key]} vs {module}: testo on-screen identico — "
                f"ogni variante porta un on-screen diverso, coerente con il "
                f"suo parlato (08-anti-patterns.md AP-02)"
            ))
        else:
            seen_onscreen[key] = module

    # Diversità tra hook base (Jaccard)
    if len(hook_base) >= 2:
        for a in range(len(hook_base)):
            for b in range(a + 1, len(hook_base)):
                wa = set(words(hook_base[a][2]))
                wb = set(words(hook_base[b][2]))
                if wa and wb:
                    j = jaccard(list(wa), list(wb))
                    if j > 0.6:
                        warnings.append((
                            hook_base[b][0],
                            f"{hook_base[a][1]} vs {hook_base[b][1]}: "
                            f"Jaccard {j:.2f} > 0.6, hook troppo simili — "
                            f"variazione drastica raccomandata"
                        ))

    # Hook extra (ricombinazione) - naming
    for lineno, module, said, shown, note, onscreen in hook_extra:
        if not re.match(
                r"^(?:Hook \d+ \(per editor\)"
                r"|Hook\d+_[A-Za-z][A-Za-z0-9]*(?:_short)?(?: \(per editor\))?)$",
                module, re.I):
            findings.append((
                lineno,
                f"riga extra '{module}' non segue pattern "
                f"'HookN_etichetta_short', 'HookN_etichetta (per editor)' o "
                f"'Hook N (per editor)'"
            ))

    # Override dichiarato dall'utente: i finding sul gate hook restano visibili
    # come warning con il motivo, cosi' l'override finisce nella ricevuta.
    overrides = load_overrides(text)
    if overrides and findings:
        motivo = "; ".join(overrides)
        warnings.extend(
            (lineno, f"[Override: hook: {motivo}] {msg}")
            for lineno, msg in findings)
        findings = []

    _report(findings, warnings)
    return 1 if findings else 0


def _report(findings, warnings):
    print(f"hook-lint: {len(findings)} finding(s), {len(warnings)} warning(s)")
    for lineno, msg in findings:
        prefix = f"L{lineno}" if lineno else "  "
        print(f"  FINDING {prefix}: {msg}")
    for lineno, msg in warnings:
        prefix = f"L{lineno}" if lineno else "  "
        print(f"  WARN    {prefix}: {msg}")
    if not findings and not warnings:
        print("  hook conformi alle regole 01-hook-system.md")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
