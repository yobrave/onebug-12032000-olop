import json, pathlib, os

CAP = 280
HERE = pathlib.Path(__file__).resolve().parent

def run():
    txt = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    good = 1 <= len(txt) <= CAP and any(ch.strip() for ch in txt)
    if good:
        out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(txt, encoding="utf-8", newline="\n")
    print(json.dumps({"chars": len(txt), "emitted": good}))

run()
