import json, sys
from decimal import Decimal, ROUND_HALF_UP
D = json.load(open("details.json")); S = json.load(open("samples.json"))
QM = {0: 1.0, 1: 1.1, 2: 1.25}; QN = {0: "Standard", 1: "Premium", 2: "Expert"}
NAMES = {1:"Tagline/Slogan",2:"Product Description",3:"Website Policies",4:"Review Writing",5:"Marketing Content",8:"Article",10:"Press Release",11:"E-Book",12:"Tech Writing",13:"Creative Writing",14:"White Paper",15:"Cover Letter",16:"CV/Resume",19:"Blog",20:"Email/Newsletter"}
P = {int(i): dict(name=NAMES[int(i)], W=d["default_wc"], B=float(d["default_price"]), r=float(d["extra_word"]), im=float(d["img_price"])) for i, d in D.items()}
def price(p, wc, img=1, qty=1, ta=0, q=0):
    return qty * QM[q] * (p["B"] + p["r"] * (wc - p["W"]) / 25 + p["im"] * (img - 1) + 25 * ta)
def shown(x): return float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
bad = [(i, k, v, price(P[int(i)], *v[0][:1], img=v[0][1], qty=v[0][2], ta=v[0][3], q=v[0][4])) for i, s in S.items() for k, v in s.items()
       if abs(price(P[int(i)], v[0][0], v[0][1], v[0][2], v[0][3], v[0][4]) - v[1]) > 1e-6]
print("formula check:", sum(len(s) for s in S.values()), "samples,", len(bad), "mismatches", bad[:3])
def options(t):
    hits = []
    for i, p in P.items():
        for q in (0, 1, 2):
            for ta in (0, 1):
                for qty in (1, 2, 3, 4):
                    for img in range(1, 30):
                        if shown(price(p, p["W"], img, qty, ta, q)) > t + 0.005: break
                        wc = p["W"]
                        while True:
                            v = price(p, wc, img, qty, ta, q)
                            if shown(v) > t + 0.005: break
                            if abs(shown(v) - t) < 0.005: hits.append(dict(id=i, wc=wc, img=img, qty=qty, ta=ta, q=q, price=v))
                            wc += 25
    return hits
if __name__ == "__main__":
    for t in map(float, sys.argv[1:]):
        hs = options(t); hs.sort(key=lambda h: (h["qty"], h["ta"], h["img"], h["q"], P[h["id"]]["name"], h["wc"]))
        print(f"\n=== ${t:.2f}: {len(hs)} ways ===")
        for h in hs:
            p = P[h["id"]]; print(f'  {p["name"]} | {h["wc"]:,} words | {QN[h["q"]]} | {"Express" if h["ta"] else "Standard"} | images {h["img"]} | qty {h["qty"]} -> ${shown(h["price"]):.2f} (exact {h["price"]:.6f})')
        json.dump(hs, open(f"hits-{t:.2f}.json", "w"), indent=1)
