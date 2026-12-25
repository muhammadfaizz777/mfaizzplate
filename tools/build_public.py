#!/usr/bin/env python3
"""Build stok.json for the public website mfaizzplate.com from the main app's stock.json.
Only public info: plate (no owner code), selling price, motor option. No modal, owner, IC, slip, agent price."""
import json, re, sys

src = sys.argv[1] if len(sys.argv) > 1 else "stock.json"
out = sys.argv[2] if len(sys.argv) > 2 else "stok.json"
data = json.load(open(src))

def money(s):
    n = re.sub(r"[^\d]", "", s or "")
    return int(n) if n else 0

items, sold = [], 0
for r in data["rows"]:
    r = list(r) + [""] * 9
    plate_raw, harga, motor_price, d, _modal, status = r[:6]
    st = status.upper()
    if "SOLD" in st:
        sold += 1
        continue
    if not plate_raw.strip() or "LOCK" in st:
        continue
    plate = re.sub(r"\s*\([^)]*\)\s*$", "", plate_raw).strip().upper()
    p = money(harga)
    if not p:
        continue
    mp = money(motor_price)
    model = re.sub(r"\s*\(\d{3,5}\)\s*", " ", d).strip() if mp else ""
    model = re.sub(r"(?i)secomd", "second", model)
    model = re.sub(r"(?i)^motor buruk$", "Motor lama", model)
    if mp:
        jenis = "motor"
    elif d.strip().lower().startswith("pada kereta"):
        jenis = "kereta"
    elif d.strip().upper() == "VOC":
        jenis = "voc"
    else:
        jenis = "slip"
    it = {"p": plate, "h": p, "m": mp, "mm": model, "j": jenis}
    items.append(it)

json.dump({"at": data["at"], "sold": sold, "items": items}, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(items)} available, {sold} sold -> {out}")
