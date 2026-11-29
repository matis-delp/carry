#!/usr/bin/env python3
"""Valide weekly.json et lessons.json (ou des fichiers de leçon isolés).
Usage : python3 tools/check_content.py            -> valide weekly.json + lessons.json
        python3 tools/check_content.py a.json ...  -> valide des leçons isolées (un objet leçon par fichier)
"""
import json, re, sys, os

BLOCKS = {"ul", "ol", "formule", "table", "ex", "warn", "note", "def"}
errs = []

def err(where, msg): errs.append(f"{where}: {msg}")

def words(x):
    if isinstance(x, str): return len(re.findall(r"\w+", x))
    if isinstance(x, list): return sum(words(i) for i in x)
    if isinstance(x, dict): return sum(words(v) for v in x.values())
    return 0

def check_block(w, b):
    if isinstance(b, str):
        if not b.strip(): err(w, "paragraphe vide")
        return
    if not isinstance(b, dict) or len(b) != 1: return err(w, f"bloc invalide {str(b)[:60]}")
    k, v = next(iter(b.items()))
    if k not in BLOCKS: return err(w, f"type de bloc inconnu '{k}'")
    if k in ("ul", "ol"):
        if not (isinstance(v, list) and v and all(isinstance(i, str) and i.strip() for i in v)): err(w, f"{k} : liste de chaînes non vides attendue")
    elif k in ("formule", "warn", "note"):
        if not (isinstance(v, str) and v.strip()): err(w, f"{k} : chaîne attendue")
    elif k == "def":
        if not (isinstance(v, list) and len(v) == 2 and all(isinstance(i, str) and i.strip() for i in v)): err(w, "def : [terme, définition]")
    elif k == "table":
        if not (isinstance(v, dict) and isinstance(v.get("cols"), list) and isinstance(v.get("rows"), list) and v["rows"]): return err(w, "table : {cols:[...], rows:[[...]]}")
        n = len(v["cols"])
        for r in v["rows"]:
            if not (isinstance(r, list) and len(r) == n and all(isinstance(c, str) for c in r)): err(w, f"table : chaque ligne doit avoir {n} cellules texte")
    elif k == "ex":
        if not (isinstance(v, dict) and isinstance(v.get("t"), str) and isinstance(v.get("l"), list) and v["l"] and all(isinstance(i, str) for i in v["l"])): err(w, "ex : {t:'titre', l:['étape', ...]}")

def check_lesson(l, where, min_words=1800):
    w = f"{where}[{l.get('id','?')}]"
    for k, t in (("id", str), ("module", str), ("n", int), ("titre", str), ("sous", str), ("duree", int), ("niveau", int), ("objectifs", list), ("sections", list), ("retenir", list), ("exos", list)):
        if not isinstance(l.get(k), t): err(w, f"champ '{k}' manquant ou mauvais type ({t.__name__})")
    if errs and errs[-1].startswith(w): return
    if not re.fullmatch(r"[a-z]+-\d+", l["id"]) or l["id"] != f"{l['module']}-{l['n']}": err(w, "id doit valoir '<module>-<n>'")
    if l["niveau"] not in (1, 2, 3): err(w, "niveau 1, 2 ou 3")
    if not 3 <= len(l["sections"]) <= 12: err(w, "3 à 12 sections")
    for i, s in enumerate(l["sections"]):
        if not (isinstance(s, dict) and isinstance(s.get("h"), str) and isinstance(s.get("b"), list) and s["b"]): err(w, f"section {i} : {{h, b:[...]}}"); continue
        for b in s["b"]: check_block(f"{w} section {i}", b)
    if not 3 <= len(l["retenir"]) <= 10: err(w, "3 à 10 points à retenir")
    for e in l.get("entretien", []):
        if not (isinstance(e, dict) and isinstance(e.get("q"), str) and isinstance(e.get("r"), str)): err(w, "entretien : [{q, r}]")
    nw = words(l["sections"])
    if nw < min_words: err(w, f"cours trop court : {nw} mots (minimum {min_words})")
    if not 6 <= len(l["exos"]) <= 14: err(w, "6 à 14 exercices")
    nnum = 0
    for i, x in enumerate(l["exos"]):
        we = f"{w} exo {i}"
        if not isinstance(x, dict): err(we, "objet attendu"); continue
        if not (isinstance(x.get("q"), str) and isinstance(x.get("e"), str) and x["q"] and x["e"]): err(we, "q et e obligatoires")
        if x.get("t") == "qcm":
            o = x.get("o")
            if not (isinstance(o, list) and len(o) == 4 and all(isinstance(i, str) and i for i in o) and len(set(o)) == 4): err(we, "o : 4 options distinctes")
            if x.get("a") not in (0, 1, 2, 3): err(we, "a : index 0 à 3")
        elif x.get("t") == "num":
            nnum += 1
            if not isinstance(x.get("r"), (int, float)) or isinstance(x.get("r"), bool): err(we, "r : nombre")
            if not isinstance(x.get("tol"), (int, float)) or x["tol"] < 0: err(we, "tol : nombre >= 0")
            if not isinstance(x.get("u"), str): err(we, "u : unité (chaîne, éventuellement vide)")
        else: err(we, "t : 'qcm' ou 'num'")
    return nw, nnum

def check_lessons_file(p):
    d = json.load(open(p, encoding="utf-8"))
    mods = d.get("modules", [])
    ids = {m.get("id") for m in mods}
    for m in mods:
        if not all(isinstance(m.get(k), str) for k in ("id", "n", "d", "col")): err(p, f"module invalide {m}")
    seen = set()
    for l in d.get("lessons", []):
        check_lesson(l, p)
        if l.get("module") not in ids: err(p, f"{l.get('id')} : module inconnu")
        if l.get("id") in seen: err(p, f"identifiant en double {l.get('id')}")
        seen.add(l.get("id"))
    for m in ids:
        ns = sorted(l["n"] for l in d.get("lessons", []) if l.get("module") == m)
        if ns and ns != list(range(1, len(ns) + 1)): err(p, f"module {m} : numéros non consécutifs {ns}")
    return len(d.get("lessons", []))

def check_weekly(p):
    w = json.load(open(p, encoding="utf-8"))
    L = {"cards": 10, "deals": 10, "oral": 6}; ids = []
    for k, n in L.items():
        for e in w.get(k, []):
            if len(e) != n: err(p, f"{k} {e[-1]} : {len(e)} éléments au lieu de {n}"); continue
            ids.append(e[-1])
            if k != "oral":
                o, a = (e[6], e[7]) if k == "cards" else (e[5], e[6])
                if not (len(o) == 4 and len(set(o)) == 4 and a in (0, 1, 2, 3)): err(p, f"{e[-1]} : options/index invalides")
    if len(ids) != len(set(ids)): err(p, "identifiants en double")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for f in sys.argv[1:]:
            r = check_lesson(json.load(open(f, encoding="utf-8")), f)
            if r: print(f"{f}: {r[0]} mots, {r[1]} exos chiffrés")
    else:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        check_weekly(os.path.join(root, "weekly.json"))
        if os.path.exists(os.path.join(root, "lessons.json")):
            print(check_lessons_file(os.path.join(root, "lessons.json")), "leçons")
    if errs:
        print("\n".join(errs)); sys.exit(1)
    print("OK")
