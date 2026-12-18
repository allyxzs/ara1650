"""Core logic for ARA 1650 (stdlib only, offline)."""

MATERIALS=[
 {"material":"Aluminum 6061","density_g_cm3":2.70,"tensile_mpa":270,"melting_c":582,"conductivity_w_mk":167},
 {"material":"Structural steel","density_g_cm3":7.85,"tensile_mpa":500,"melting_c":1510,"conductivity_w_mk":50},
 {"material":"Titanium Ti-6Al-4V","density_g_cm3":4.43,"tensile_mpa":900,"melting_c":1660,"conductivity_w_mk":7},
 {"material":"Copper","density_g_cm3":8.96,"tensile_mpa":220,"melting_c":1085,"conductivity_w_mk":401},
 {"material":"Oak wood","density_g_cm3":0.72,"tensile_mpa":90,"melting_c":0,"conductivity_w_mk":0.17},
 {"material":"CFRP composite","density_g_cm3":1.60,"tensile_mpa":600,"melting_c":0,"conductivity_w_mk":5},
 {"material":"Magnesium alloy","density_g_cm3":1.74,"tensile_mpa":250,"melting_c":650,"conductivity_w_mk":96},
 {"material":"Glass (soda-lime)","density_g_cm3":2.50,"tensile_mpa":50,"melting_c":1400,"conductivity_w_mk":1}]
def compute(d):
    min_t=float(d.get("min_tensile_mpa",200)); max_d=float(d.get("max_density_g_cm3",8))
    if min_t<0 or max_d<=0: raise ValueError("invalid limits")
    rows=[]
    for m in MATERIALS:
        r=dict(m); r["specific_strength"]=round(m["tensile_mpa"]/m["density_g_cm3"],2)
        r["passes"]=m["tensile_mpa"]>=min_t and m["density_g_cm3"]<=max_d; rows.append(r)
    rows.sort(key=lambda r:-r["specific_strength"])
    passing=[r["material"] for r in rows if r["passes"]]
    return {"min_tensile_mpa":min_t,"max_density_g_cm3":max_d,"passing_count":len(passing),
      "best_specific_strength":rows[0]["specific_strength"],"best_material":rows[0]["material"],
      "passing":passing,"materials":rows}

DEMO={'min_tensile_mpa': 200, 'max_density_g_cm3': 8.0}
SERIES=[('Aluminum', 270), ('Steel', 500), ('Titanium', 900), ('Copper', 220), ('Oak', 90), ('CFRP', 600)]
