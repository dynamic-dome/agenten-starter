"""Rechnet Schwellen für einen Regelkreis aus, der schlechte Ergebnisse in Blöcken zählt.

Aufruf: python schwelle.py <blockgröße> <ausgangsquote> <grenzquote>
Beispiel: python schwelle.py 20 0.15 0.5
Annahme: Die Ergebnisse eines Blocks sind voneinander unabhängig.
"""
import sys
from math import comb


def mindestens(k, n, p):
    """Wahrscheinlichkeit für k oder mehr schlechte Ergebnisse unter n."""
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def tabelle(n, ausgang, grenze):
    return [(k, mindestens(k, n, ausgang), mindestens(k, n, grenze)) for k in range(1, n + 1)]


def main(werte):
    try:
        n, ausgang, grenze = int(werte[0]), float(werte[1]), float(werte[2])
        if len(werte) != 3 or not (1 <= n <= 1000 and 0 < ausgang < grenze < 1):
            raise ValueError
    except (IndexError, ValueError):
        print(__doc__, file=sys.stderr)
        print("Gebraucht: Blockgröße 1 bis 1000 und 0 < Ausgangsquote < Grenzquote < 1", file=sys.stderr)
        return 2
    print(f"Block {n}, Ausgangsquote {ausgang:.0%}, Grenzquote {grenze:.0%}")
    print("Eingriff ab | Fehlalarm je Block | an der Grenze erkannt")
    brauchbar = [z for z in tabelle(n, ausgang, grenze) if z[1] < 0.5 < z[2]]
    for k, falsch, erkannt in brauchbar:
        print(f"{k:>8}/{n} | {falsch:>18.1%} | {erkannt:>21.1%}")
    print("Gezeigt sind nur Zeilen mit weniger als 50 % Fehlalarm und mehr als 50 % Erkennung.")
    if not any(falsch <= 0.1 and erkannt >= 0.8 for _, falsch, erkannt in brauchbar):
        print("Keine Schwelle trennt gut (höchstens 10 % Fehlalarm, mindestens 80 % Erkennung): Block vergrößern.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
