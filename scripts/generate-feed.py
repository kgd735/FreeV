#!/usr/bin/env python3
"""从 free-vpn-db.yaml 生成 data.json（机器可读全量数据）+ feed.xml（Atom 变更订阅）。

由 sync.sh 在每次同步时调用，产物写到仓库根目录，随推送发布到 GitHub Pages：
  https://kgd735.github.io/FreeV/data.json
  https://kgd735.github.io/FreeV/feed.xml

generated_at 取条目里最晚的 last_verified 日期（确定性输出），
避免数据库没变时仅因时间戳不同就产生无意义提交。
feed 只收新增（change_log 以 "日期: added" 开头）与移除记录，最新 30 条。
"""
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

root = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "free-vpn-db.yaml"
db = yaml.safe_load(src.read_text(encoding="utf-8"))
entries = db.get("entries", [])


def change_date(e):
    m = re.match(r"(\d{4}-\d{2}-\d{2})", e.get("change_log") or "")
    return m.group(1) if m else str(e.get("last_verified") or "1970-01-01")


latest_verified = max((str(e.get("last_verified") or "") for e in entries), default="")

# data.json: 带小头的机器可读全量副本
payload = {
    "generated_at": f"{latest_verified}T00:00:00Z" if latest_verified else None,
    "schema_version": db.get("schema_version"),
    "last_full_review": db.get("last_full_review"),
    "counts": {
        "entries": len(entries),
        "active": sum(1 for e in entries if e.get("status") == "active"),
        "uncertain": sum(1 for e in entries if e.get("status") == "uncertain"),
        "residential_ip": sum(
            1
            for e in entries
            if str((e.get("residential_ip") or {}).get("has")).lower() in ("true", "partial")
        ),
        "removed": len(db.get("removed") or []),
        "discontinued": len(db.get("discontinued") or []),
    },
    "entries": entries,
    "removed": db.get("removed") or [],
    "discontinued": db.get("discontinued") or [],
}
(root / "data.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
)

# feed.xml: Atom，最新变更在前（前 30 条），含移除记录
items = []
for e in entries:
    if "added" not in (e.get("change_log") or "")[:80]:
        continue  # 只报新增 + 移除，每周复核的订正不进 feed
    items.append(
        (
            change_date(e),
            e["name"],
            e.get("official_url") or "https://kgd735.github.io/FreeV/",
            (e.get("change_log") or "")[:500],
            f"urn:freev:{e['id']}:{change_date(e)}",
        )
    )
for r in db.get("removed") or []:
    items.append(
        (
            str(r.get("removed_date") or "1970-01-01"),
            f"[已移除] {r['name']}",
            "https://kgd735.github.io/FreeV/",
            (r.get("reason") or "")[:500],
            f"urn:freev:removed:{r['id']}:{r.get('removed_date')}",
        )
    )
items.sort(key=lambda x: x[0], reverse=True)
items = items[:30]
updated = items[0][0] + "T00:00:00Z" if items else "1970-01-01T00:00:00Z"
rows = "\n".join(
    f'  <entry><title>{escape(t)}</title><link href="{escape(u, {chr(34): "&quot;"})}"/>'
    f"<id>{escape(i)}</id><updated>{d}T00:00:00Z</updated>"
    f"<summary>{escape(s)}</summary></entry>"
    for d, t, u, s, i in items
)
feed = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>免费 VPN 数据库 · 变更订阅</title>
  <link href="https://kgd735.github.io/FreeV/"/>
  <link rel="self" href="https://kgd735.github.io/FreeV/feed.xml"/>
  <id>urn:freev:feed</id>
  <updated>{updated}</updated>
{rows}
</feed>
"""
(root / "feed.xml").write_text(feed, encoding="utf-8")
print(payload["counts"], "feed items:", len(items), "latest:", items[0][0], items[0][1])
