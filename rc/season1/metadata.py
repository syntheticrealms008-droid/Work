"""python3 rc/season1/metadata.py -> rc/season1/metadata.json + METADATA.md (title, description, tags, pinned comment per Short)."""
import json, os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
PLAYLIST = "https://www.youtube.com/playlist?list=PLPlj69Sf-K0k"
QUESTIONS = [
 "If a machine gave back something you'd lost, what would it be? Tell me below.",
 "Would you have told him what to do, or kept quiet like Noah? Tell me below.",
 "What do you think the machine took from Noah this time? Theories welcome.",
 "Is Walt telling the whole truth? Tell me what you think.",
 "Who do you trust in Wren Falls so far? Tell me below.",
 "What would you do with five hours and a ring? Tell me below.",
 "Who do you think wrote the tag? Drop your theory below.",
 "Which character would you want to see more of? Tell me below.",
]
TAGS = ["animated mystery series", "supernatural mystery", "laundromat mystery", "mystery shorts", "animated shorts", "creepy story", "short film", "2:17 a.m.", "Return Cycle", "missing mother", "washing machine mystery"]
out, md = [], ["# Return Cycle — Season 1 YouTube metadata (one entry per Short)\n", "Category: Film & Animation. Audience: not made for kids. Playlist: Return Cycle — Season 1 (watch in order), " + PLAYLIST + "\n"]
shorts = []
for m in [f"e{i:02d}" for i in range(1, 13)]:
    p = os.path.join(HERE, m + ".py")
    if not os.path.exists(p): continue
    mod = importlib.import_module(m)
    for sh in mod.SHORTS: shorts.append((mod, sh))
for i, (mod, sh) in enumerate(shorts):
    sid = f"e{sh['ep']:02d}s{sh['part']:02d}"; nxt = shorts[i + 1][1]["title"] if i + 1 < len(shorts) else "Season 2 is coming."
    desc = f"""{sh['log']}

Return Cycle is an animated supernatural mystery series. Every night at 2:17, Washer No. 7 returns one lost thing to someone about to make the biggest choice of their life.

Season 1, Episode {sh['ep']}: {mod.NAME} (Part {sh['part']} of 6)
Next: {nxt}

💬 {QUESTIONS[i % len(QUESTIONS)]}
🔔 Subscribe so you don't miss the next night at 2:17.
▶ Watch in order: {PLAYLIST}

Original story, characters and art. Narration uses AI-generated voices. Music and sound design are original.

#ReturnCycle #MysterySeries #AnimatedMystery"""
    rec = {"id": sid, "file": f"out/rc-{sid}.mp4", "title": sh["title"], "description": desc, "tags": TAGS, "category": "Film & Animation", "madeForKids": False, "pinned_comment": QUESTIONS[i % len(QUESTIONS)], "playlist": "Return Cycle — Season 1 (watch in order)"}
    out.append(rec); md.append(f"\n## {sid} — {sh['title']}\n\n```\n{desc}\n```\nPinned comment: {rec['pinned_comment']}\n")
json.dump(out, open(os.path.join(HERE, "metadata.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(HERE, "METADATA.md"), "w").write("\n".join(md))
print(len(out), "entries; longest title", max(len(r['title']) for r in out), "chars")
