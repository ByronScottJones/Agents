#!/usr/bin/env python3
import json, glob, os, datetime
base = os.path.expanduser("~/.claude/projects")
rows = []
for f in glob.glob(f"{base}/*/*.jsonl"):
    title = first = cwd = None; n = 0
    with open(f, errors="ignore") as fh:
        for line in fh:
            try: d = json.loads(line)
            except Exception: continue
            t = d.get("type")
            if t in ("ai-title", "summary"):
                title = d.get("aiTitle") or d.get("title") or d.get("summary") or title
            if t == "user" and not d.get("isMeta"):
                n += 1
                cwd = cwd or d.get("cwd")
                if not first:
                    c = d.get("message", {}).get("content")
                    if isinstance(c, list):
                        c = " ".join(p.get("text", "") for p in c if isinstance(p, dict))
                    if isinstance(c, str) and not c.lstrip().startswith("<"):
                        first = " ".join(c.split())
    rows.append((os.path.getmtime(f), os.path.basename(f)[:-6], cwd or os.path.basename(os.path.dirname(f)), n, title or first or "(no summary)"))
for m, sid, cwd, n, s in sorted(rows, reverse=True):
    print(f"{datetime.datetime.fromtimestamp(m):%Y-%m-%d %H:%M}  {sid[:8]}  {n:>3} msgs  {cwd.replace(os.path.expanduser('~'),'~')}\n    {s[:110]}")
