
import json,sys
from .core import compute, DEMO, SERIES
from .server import serve
CHART='<svg xmlns="http://www.w3.org/2000/svg" width="760" height="360" viewBox="0 0 760 360"><rect width="760" height="360" fill="#0b0e16"/><text x="36" y="42" fill="#f4f6fb" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1650 — Materials Science Explorer</text><rect x="60" y="228" width="64" height="72" rx="10" fill="#fbbf24"/><text x="92" y="220" text-anchor="middle" fill="#e8ecf5" font-size="15">270</text><text x="92" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Aluminum</text><rect x="165" y="167" width="64" height="133" rx="10" fill="#fbbf24"/><text x="197" y="159" text-anchor="middle" fill="#e8ecf5" font-size="15">500</text><text x="197" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Steel</text><rect x="270" y="60" width="64" height="240" rx="10" fill="#fbbf24"/><text x="302" y="52" text-anchor="middle" fill="#e8ecf5" font-size="15">900</text><text x="302" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Titanium</text><rect x="375" y="241" width="64" height="59" rx="10" fill="#fbbf24"/><text x="407" y="233" text-anchor="middle" fill="#e8ecf5" font-size="15">220</text><text x="407" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Copper</text><rect x="480" y="276" width="64" height="24" rx="10" fill="#fbbf24"/><text x="512" y="268" text-anchor="middle" fill="#e8ecf5" font-size="15">90</text><text x="512" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Oak</text><rect x="585" y="140" width="64" height="160" rx="10" fill="#fbbf24"/><text x="617" y="132" text-anchor="middle" fill="#e8ecf5" font-size="15">600</text><text x="617" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">CFRP</text></svg>\n'
def main(argv=None):
    args=[x for x in (argv or sys.argv[1:]) if not x.startswith("--lang")]
    # drop --lang value if present
    raw=argv or sys.argv[1:]; args=[]; skip=False
    for x in raw:
        if skip: skip=False; continue
        if x=="--lang": skip=True; continue
        if x.startswith("--lang="): continue
        args.append(x)
    if not args or args[0]=="demo": print(json.dumps(compute(DEMO),indent=2,ensure_ascii=False)); return 0
    if args[0]=="--version": print("ara1650 1.0.0"); return 0
    if args[0]=="serve": serve(); return 0
    if args[0]=="grafico":
        if len(args)>1: open(args[1],"w").write(CHART)
        else: sys.stdout.write(CHART)
        return 0
    if args[0]=="compare":
        data=json.load(open(args[1])) if len(args)>1 else DEMO
        print(json.dumps(compute(data),indent=2,ensure_ascii=False)); return 0
    print("usage: demo | compare [file.json] | grafico [out.svg] | serve | --version",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
