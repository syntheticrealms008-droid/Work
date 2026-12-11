"""Season 1 script generator: python3 rc/season1/gen.py -> rc/season1/eNNsM/script.json + index.json + SEASON.md
Each Short: dict(ep, part, title, log, next?, lullaby?, lines=["who|shot|text [## key=val,...]", ...]); shot 'same' keeps the previous panel."""
import json, os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
MODS = ["e01", "e02", "e03", "e04", "e05", "e06", "e07", "e08", "e09", "e10", "e11", "e12"]
index, md = [], ["# Return Cycle — Season 1 (private script book)\n"]
for m in MODS:
    if not os.path.exists(os.path.join(HERE, m + ".py")): continue
    mod = importlib.import_module(m)
    md.append(f"\n## Episode {mod.EP}: {mod.NAME}\n{mod.BLURB}\n")
    for sh in mod.SHORTS:
        sid = f"e{sh['ep']:02d}s{sh['part']:02d}"; d = os.path.join(HERE, sid); os.makedirs(d, exist_ok=True)
        lines = []
        for i, raw in enumerate(sh["lines"]):
            who, shot, text = [x.strip() for x in raw.split("|", 2)]
            extra = {}
            if " ##" in text:
                text, kv = text.split(" ##", 1); text = text.strip()
                for pair in kv.split(","):
                    k, v = pair.split("=", 1); extra[k.strip()] = float(v) if k.strip() in ("pause", "speed") else v.strip()
            ln = {"id": f"L{i+1}", "who": who, "shot": shot, "text": text}; ln.update(extra); lines.append(ln)
        spec = {"title": sh["title"], "ep": sh["ep"], "part": sh["part"], "lead": 0.45, "tail": 3.2, "lullaby": sh.get("lullaby", False), "next": sh.get("next", "Next night at 2:17"), "seed": sh["ep"] * 10 + sh["part"], "lines": lines}
        json.dump(spec, open(os.path.join(d, "script.json"), "w"), indent=1, ensure_ascii=False)
        index.append({"id": sid, "ep": sh["ep"], "part": sh["part"], "title": sh["title"], "log": sh["log"], "words": sum(len(l["text"].split()) for l in lines)})
        md.append(f"\n### {sid} — {sh['title']}\n*{sh['log']}*\n\n" + "\n".join(f"- **{l['who']}** `{l['shot']}` {l['text']}" for l in lines) + "\n")
json.dump(index, open(os.path.join(HERE, "index.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(HERE, "SEASON.md"), "w").write("\n".join(md))
print(len(index), "shorts,", sum(i["words"] for i in index), "words")
