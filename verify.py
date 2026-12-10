#!/usr/bin/env python3
"""Independent consistency checks for source tables and outputs (stdlib only)."""
from pathlib import Path
import csv,json,math,hashlib
B=Path(__file__).resolve().parent

def rows(name):
 with (B/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def close(a,b,tol=0.005):
 assert math.isclose(float(a),float(b),rel_tol=0,abs_tol=tol),(a,b)
source={r['measure']:float(r['value']) for r in rows('data/published_effects.csv')}
c={r['criterion']:r for r in rows('data/validation_counts.csv')}
p={r['criterion']:r for r in rows('outputs/validation_ppvs.csv')}
for key,item in c.items():close(p[key]['ppv_percent'],100*int(item['confirmed'])/int(item['assessed']))
close(p['Either Q51.0 or Q52.0']['ppv_percent'],100*167/292)
close(p['Both Q51.0 and Q52.0']['ppv_percent'],100*78/84)
a=json.loads((B/'outputs/aggregate_checks.json').read_text(encoding='utf-8'))
close(a['type_I_retained_percent'],100*source['Retained Type I cases']/source['Initial cases'])
close(a['excluded_percent'],100*source['Excluded cases']/source['Initial cases'])
close(a['gender_gap_share_ages_20_42_percent'],100*(30.37-8.97)/30.37)
close(a['gender_gap_share_ages_32_42_percent'],100*(30.57-3.67)/30.57)
close(a['education_explains_fraction_percent'],100*(16.9-11.85)/16.9)
close(a['education_plus_occupation_fraction_percent'],100*(16.9-9.92)/16.9)
close(a['survey_earnings_effect_as_percent_of_control_mean'],100*source['Survey adjusted earnings coefficient']/source['Survey comparison earnings mean'])
assert len(list((B/'figures').glob('*.png')))==5
for f in (B/'figures').glob('*.png'):assert f.read_bytes().startswith(bytes.fromhex('89504e470d0a1a0a'))
print('PASS: aggregate counts, PPVs, gaps, education shares, survey check, all five regenerated PNGs')
