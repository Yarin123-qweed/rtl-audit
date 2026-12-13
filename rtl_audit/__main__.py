import argparse,json
from pathlib import Path
from . import audit

def main():
    p=argparse.ArgumentParser(description='Audit local HTML files for RTL and accessibility hints.')
    p.add_argument('path',type=Path); p.add_argument('--json',action='store_true'); p.add_argument('--strict',action='store_true'); a=p.parse_args()
    files=sorted(a.path.rglob('*.html')) if a.path.is_dir() else [a.path]
    if not files: p.error('No HTML files found')
    try: results=[{'file':str(f),'issues':audit(f.read_text(encoding='utf-8-sig'))} for f in files]
    except (OSError,UnicodeError) as e: p.error(str(e))
    if a.json: print(json.dumps(results,ensure_ascii=False,indent=2))
    else:
        for r in results:
            print(r['file'])
            for i in r['issues']: print(f"  {i['line']}: {i['code']} — {i['message']}")
            if not r['issues']: print('  No findings')
    return int(a.strict and any(r['issues'] for r in results))
if __name__=='__main__': raise SystemExit(main())
