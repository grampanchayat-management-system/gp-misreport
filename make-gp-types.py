#!/usr/bin/env python3
"""LGD चा "गाव ↔ स्थानिक संस्था" एक्सपोर्ट (CSV) वरून gp-types.json बनवते.
वापर:  python3 make-gp-types.py lgd-export.csv gp-directory.json > gp-types.json
CSV स्तंभ (नावे LGD प्रमाणे; इंग्रजी शीर्षके): village_code, local_body_code, local_body_name, local_body_type
 - local_body_type मध्ये 'panchayat' नसेल (नगरपंचायत/नगरपरिषद/महानगरपालिका) -> "N"
 - एकाच ग्रामपंचायतीत अनेक गावे असतील तर एक (ग्रा.पं. नावाशी जुळणारे, नसेल तर पहिले) ठेवून बाकी -> "G:<मुख्य गाव कोड>" (यादीत दिसतात)
"""
import csv, json, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')))
out, groups = {}, {}
for r in rows:
    vc, lb, t = r['village_code'].strip(), r['local_body_code'].strip(), r['local_body_type'].lower()
    if 'panchayat' not in t or 'nagar' in t:
        out[vc] = 'N'; continue
    groups.setdefault(lb, []).append(r)
name = {}
d = json.load(open(sys.argv[2], encoding='utf-8'))
for s in d.values():
    for ds in s.values():
        for vs in ds.values():
            for n, c in vs: name[c] = n
for lb, g in groups.items():
    keep = next((x for x in g if name.get(x['village_code'].strip()) == x['local_body_name'].strip()), g[0])
    for x in g:
        if x is not keep: out[x['village_code'].strip()] = 'G:' + keep['village_code'].strip()
json.dump(out, sys.stdout, ensure_ascii=False)
