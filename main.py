import json, pathlib, os

CAP = 280
BASE = pathlib.Path(os.path.realpath(__file__)).parent

def main():
    txt = (BASE / "entry.txt").read_text(encoding="utf-8").strip()
    nonblank = any(ch.strip() for ch in txt)
    within = 1 <= len(txt) <= CAP
    if nonblank and within:
        out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(txt, encoding="utf-8", newline="\n")
        print(json.dumps({"delivered": True, "chars": len(txt), "cap": CAP}))
    else:
        print(json.dumps({"delivered": False, "chars": len(txt), "cap": CAP}))

main()
