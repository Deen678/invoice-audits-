import json, sys
from decimal import Decimal, ROUND_HALF_UP
D = json.load(open("details.json"))
QM = {0: 1.0, 1: 1.1, 2: 1.25}; QN = {0: "Standard", 1: "Premium", 2: "Expert"}
SEC = {"Order Content": list(range(1,16))}
BTN = {1:"Tagline/Slogan",2:"Product Description",3:"Affiliate Marketing",4:"Review Writing",5:"Website Policies",6:"Email/Newsletter",7:"Blog",8:"Article",9:"Website Content",10:"Press Release",11:"E-Book",12:"Technical Writing",13:"Creative Writing",14:"White Paper",15:"Resume/Cover Letter"}
where = {i: s for s, ids in SEC.items() for i in ids}
P = {}
for i, d in D.items():
    i = int(i); key = (d["default_wc"], d["default_price"], d["extra_word"], d["img_price"], BTN[i].rstrip("s"))
    P.setdefault(key, dict(ids=[], W=d["default_wc"], B=float(d["default_price"]), r=float(d["extra_word"]), im=float(d["img_price"])))["ids"].append(i)
P = list(P.values())
for p in P: p["name"] = "button " + BTN[p["ids"][0]] + " = server " + " ".join(D[str(p["ids"][0])]["name"].split()).title()
EXPRESS = 0.27   # inktoink.com: Express adds $0.27, and each extra image multiplies the price by 1.15
def price(p, wc, img=1, qty=1, ta=0, q=0): return qty * QM[q] * (p["B"] + p["r"] * (wc - p["W"]) / 25 + EXPRESS * ta) * 1.15 ** (img - 1)
def shown(x): return float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
def options(t):
    hits = []
    for p in P:
        for q in (0, 1, 2):
            for ta in (0, 1):
                for qty in range(1, 11):
                    for img in range(1, 40):
                        if shown(price(p, p["W"], img, qty, ta, q)) > t + 0.005: break
                        wc = p["W"]
                        while shown(price(p, wc, img, qty, ta, q)) <= t + 0.005:
                            v = price(p, wc, img, qty, ta, q)
                            if abs(shown(v) - t) < 0.005: hits.append(dict(id=p["ids"][0], name=p["name"], wc=wc, img=img, qty=qty, ta=ta, q=q, price=v))
                            wc += 25
    return hits
if __name__ == "__main__":
    for t in map(float, sys.argv[1:]):
        hs = options(t); hs.sort(key=lambda h: (h["qty"], h["ta"], h["img"], h["q"], h["name"], h["wc"]))
        print(f"=== ${t:.2f}: {len(hs)} ways ===")
        for h in hs: print(f'  {h["name"]} | {h["wc"]:,} words | {QN[h["q"]]} | {"Express" if h["ta"] else "Standard"} | images {h["img"]} | qty {h["qty"]} -> ${shown(h["price"]):.2f} (exact {h["price"]:.6f})')
        json.dump(hs, open(f"hits-{t:.2f}.json", "w"), indent=1)
