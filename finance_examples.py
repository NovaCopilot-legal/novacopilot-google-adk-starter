"""Keyless DORA, MiCA and AMLR checks for finance and crypto agents.

Each call returns source-bound content, the legal basis, a SHA-256 hash and
any open gap. Run: python finance_examples.py
"""
import json, urllib.parse, urllib.request

BASE = "https://legal.exploreworldai.com/api/public/v1"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "NovaOpenAgent"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

dora = get(f"{BASE}/dora-agent/art-17-19")
print(dora["title"])
for r in dora["requirements"]:
    print(f"- {r['provision']}: {r['title']}")
print(f"SHA-256: {dora['hash']}\n{dora['brand_source']}\n")

for slug in ("mica-crypto-service-authorisation", "amlr-business-application"):
    path = urllib.parse.quote(f"/en/questions/{slug}", safe="")
    d = get(f"{BASE}/short-answer?path={path}")
    item = d["item"]
    print(f"{item['question']}\n{item['answer']}")
    for s in item["sources"]:
        print(f"Legal basis: {s['name']}, {s['basis']} ({s['url']})")
    if item.get("gap"):
        print(f"Gap: {item['gap']}")
    print(f"SHA-256: {item['sha256']}\n{d['brand_source']}\n")
