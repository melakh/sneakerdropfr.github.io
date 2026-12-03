#!/usr/bin/env python3
"""deals_affilies.py : bannières Solebox Christmas Sale -30 % (04/12 → 21/12) et Snipes soldes d'hiver jusqu'à -50 % (04/12 → 31/01/2027), sans code."""
import sys, shutil
P = sys.argv[1] if len(sys.argv) > 1 else "/root/deals_affilies.py"
s = open(P, encoding="utf-8").read()
if "CHRISTMAS SALE SOLEBOX" in s:
    print("Déjà patché."); sys.exit(0)
ENTRY = '''PROMOS = [
    {"code": "", "text": "CHRISTMAS SALE SOLEBOX", "label": "-30% sur une sélection, du 04/12 au 21/12",
     "url": "https://www.awin1.com/cread.php?awinmid=20964&awinaffid=2855487&ued=https%3A%2F%2Fwww.solebox.com%2Ffr-fr%2Fc%2Fchristmas-sale-4171",
     "start": "2026-12-04", "end": "2026-12-21"},
    {"code": "", "text": "SOLDES D'HIVER SNIPES", "label": "jusqu'à -50%, du 04/12 au 31/01",
     "url": "https://www.awin1.com/cread.php?awinmid=122628&awinaffid=2855487&ued=https%3A%2F%2Fwww.snipes.com%2Ffr-fr%2Fc%2Fsale-660",
     "start": "2026-12-04", "end": "2027-01-31"},
'''
if s.count("PROMOS = [\n") != 1:
    sys.exit("Ancre PROMOS introuvable — rien modifié")
shutil.copy(P, P + ".bak_xmas")
open(P, "w", encoding="utf-8").write(s.replace("PROMOS = [\n", ENTRY, 1))
print("OK — bannières Christmas Sale Solebox (04/12–21/12) et soldes d'hiver Snipes (04/12–31/01) ajoutées (sauvegarde " + P + ".bak_xmas)")
