#!/usr/bin/env python3
"""check-voice-patterns-sync: la lista pattern del documento e il linter dicono le stesse cose?

La lista sta in references/07-review-gates.md (sezione "Lista pattern") e i
pattern stanno in scripts/voice-lint.py. Le due copie si tengono allineate a
mano: questo controllo le confronta e segnala le differenze.

Cosa verifica:
  1. Vocabolario: ogni parola o espressione del documento e' nel linter, e ogni
     parola del linter ha una radice presente nel documento.
  2. Espressioni letterali: ogni espressione del documento (senza segnaposto
     X, Y, ... o <...>) fa scattare almeno un pattern del linter.
  3. Ponti ammessi: la lista del documento e APPROVED_BRIDGES sono identiche.

Uso:
    python3 scripts/check-voice-patterns-sync.py [cartella della skill]

Exit 0 allineate, 1 differenze trovate.
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
DOC = ROOT / "references" / "07-review-gates.md"
LINTER = ROOT / "scripts" / "voice-lint.py"


def load_linter():
    spec = importlib.util.spec_from_file_location("voice_lint", LINTER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def doc_section(text):
    start = text.index("### Lista pattern")
    end = text.index("### Pattern da NON flaggare", start)
    return text[start:end]


def split_blocks(section):
    """Divide la sezione nei blocchi di vocabolario, pattern regex e ponti."""
    vocab_start = section.index("#### Vocabolario flaggato")
    regex_start = section.index("#### Pattern regex")
    bridges_start = section.index("**Ponti ammessi")
    bridges_end = section.index("- La lista", bridges_start)
    return (section[vocab_start:regex_start],
            section[regex_start:bridges_start],
            section[bridges_start:bridges_end])


def ticks(text):
    return re.findall(r"`([^`]+)`", text)


def is_placeholder(phrase):
    return bool(re.search(r"\.\.\.|<|\bX\b|\bY\b|\bun\|una\b|\/", phrase))


def main():
    lint = load_linter()
    norm = lint.normalize
    section = doc_section(DOC.read_text(encoding="utf-8"))
    vocab, regex_part, bridges = split_blocks(section)
    problems = []

    # 1. vocabolario
    doc_words = [norm(w) for w in ticks(vocab)]
    code_words = set(lint.FLAGGED_WORDS) | set(lint.FLAGGED_PHRASES)
    for w in doc_words:
        if w not in code_words:
            problems.append(f"vocabolario: '{w}' e' nel documento e non nel linter")
    roots = {w[:5] for w in doc_words}
    for w in sorted(lint.FLAGGED_WORDS):
        if w[:5] not in roots:
            problems.append(f"vocabolario: '{w}' e' nel linter e non nel documento")

    # 2. espressioni letterali
    literal_total = skipped = 0
    for phrase in ticks(regex_part):
        if is_placeholder(phrase):
            skipped += 1
            continue
        literal_total += 1
        probe = f"Questo e' il parlato. {phrase} E poi si continua."
        names = {flag[0] for flag in lint.check_line(probe)}
        if not names:
            problems.append(f"espressione: '{phrase}' e' nel documento e il linter non la segnala")

    # 3. ponti ammessi
    def clean(b):
        return norm(b).rstrip(".,?!")
    doc_bridges = {clean(b) for b in ticks(bridges)}
    code_bridges = {clean(b) for b in lint.APPROVED_BRIDGES}
    for b in sorted(doc_bridges - code_bridges):
        problems.append(f"ponti: '{b}' e' nel documento e non in APPROVED_BRIDGES")
    for b in sorted(code_bridges - doc_bridges):
        problems.append(f"ponti: '{b}' e' in APPROVED_BRIDGES e non nel documento")

    print(f"vocabolario: {len(doc_words)} voci nel documento, {len(code_words)} nel linter")
    print(f"espressioni letterali provate: {literal_total} (saltate perche' con segnaposto: {skipped})")
    print(f"ponti ammessi: {len(doc_bridges)} nel documento, {len(code_bridges)} nel linter")
    if problems:
        print()
        for p in problems:
            print(" -", p)
        print(f"\nFAIL: {len(problems)} differenze")
        return 1
    print("PASS: documento e linter allineati")
    return 0


if __name__ == "__main__":
    sys.exit(main())
