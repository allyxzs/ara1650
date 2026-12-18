# ARA 1650 — Materials Science Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1650 logo">

> Compare real material properties before you choose.

## What it does

Materials Science Explorer is a local-first Python agent for material properties comparison. It serves a dark premium dashboard (material sample bars, accent #fbbf24) with a complete EN/PT/ES interface (English by default, preference saved), a JSON API and a CLI. Zero dependencies, standard library only, no external network, no telemetry.

## Demo

```bash
./bin/ara1650 demo
./bin/ara1650 compare exemplo/materiais.json
```

Input (`exemplo/materiais.json`):

```json
{
  "min_tensile_mpa": 200,
  "max_density_g_cm3": 8.0
}
```

Output:

```json
{
  "min_tensile_mpa": 200.0,
  "max_density_g_cm3": 8.0,
  "passing_count": 5,
  "best_specific_strength": 375.0,
  "best_material": "CFRP composite",
  "passing": [
    "CFRP composite",
    "Titanium Ti-6Al-4V",
    "Magnesium alloy",
    "Aluminum 6061",
    "Structural steel"
  ],
  "materials": [
    {
      "material": "CFRP composite",
      "density_g_cm3": 1.6,
      "tensile_mpa": 600,
      "melting_c": 0,
      "conductivity_w_mk": 5,
      "specific_strength": 375.0,
      "passes": true
    },
    {
      "material": "Titanium Ti-6Al-4V",
      "density_g_cm3": 4.43,
      "tensile_mpa": 900,
      "melting_c": 1660,
      "conductivity_w_mk": 7,
      "specific_strength": 203.16,
      "passes": true
    },
    {
      "material": "Magnesium alloy",
      "density_g_cm3": 1.74,
      "tensile_mpa": 250,
      "melting_c": 650,
      "conductivity_w_mk": 96,
      "specific_strength": 143.68,
      "passes": true
    },
    {
      "material": "Oak wood",
      "density_g_cm3": 0.72,
      "tensile_mpa": 90,
      "melting_c": 0,
      "conductivity_w_mk": 0.17,
      "specific_strength": 125.0,
      "passes": false
    },
    {
      "material": "Aluminum 6061",
      "density_g_cm3": 2.7,
      "tensile_mpa": 270,
      "melting_c": 582,
      "conductivity_w_mk": 167,
      "specific_strength": 100.0,
      "passes": true
    },
    {
      "material": "Structural steel",
      "density_g_cm3": 7.85,
      "tensile_mpa": 500,
      "melting_c": 1510,
      "conductivity_w_mk": 50,
      "specific_strength": 63.69,
      "passes": true
    },
    {
      "material": "Copper",
      "density_g_cm3": 8.96,
      "tensile_mpa": 220,
      "melting_c": 1085,
      "conductivity_w_mk": 401,
      "specific_strength": 24.55,
      "passes": false
    },
    {
      "material": "Glass (soda-lime)",
      "density_g_cm3": 2.5,
      "tensile_mpa": 50,
      "melting_c": 1400,
      "conductivity_w_mk": 1,
      "specific_strength": 20.0,
      "passes": false
    }
  ]
}
```

![Screenshot](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```bash
./bin/ara1650 serve        # http://127.0.0.1:16500
./bin/ara1650 --version
./bin/ara1650 grafico assets/grafico.svg
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1650","porta":16500}`
- `GET /api/demo` → deterministic offline demo result
- `POST /api/compare` → JSON body like `exemplo/materiais.json`, returns the analysis

## Tests

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacy

Everything runs on your machine at 127.0.0.1:16500. No data leaves the device; the demo uses fixed fictional data and works fully offline.

## Honest limits

Typical textbook values for teaching; real alloys vary by grade and treatment. Not a substitute for certified datasheets or engineering sign-off.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
