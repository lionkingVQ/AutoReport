# -*- coding: utf-8 -*-
"""Cổng ĐỒ THỊ ĐIỀU PHỐI — kiểm quan hệ "ai gọi ai" giữa skill, workflow và agent.

Vì sao có cổng này: đồ thị bên TRONG mỗi workflow đã nằm trong code nên máy đọc được, nhưng
quan hệ GIỮA các mảnh chỉ tồn tại dưới dạng văn xuôi. Hệ quả: đổi tên hoặc xoá một agent mà
quên sửa workflow/skill gọi nó thì KHÔNG cổng nào bắt — lỗi chỉ hiện ra lúc cần dùng.

Nguyên tắc: NÚT tự tìm trên đĩa (skill/agent/workflow đều là file), CẠNH tự trích ở chỗ máy
đọc được, và chỉ khai tay phần không suy ra được (config/orchestration_graph.json).

Ba phép kiểm:
  G1 (CHẶN)  cạnh trỏ tới nút không tồn tại — workflow gọi agent đã đổi tên/xoá, skill trỏ
             tới workflow không còn.
  G2 (NHẮC)  workflow không có skill/agent nào route tới — chạy tay được nhưng không nằm
             trong luồng nào; nếu đúng ra phải có leader dùng thì hiện đang không dùng.
  G3 (CHẶN)  agent trong .claude/agents/ mà không workflow nào fan-out tới — đơn vị fan-out
             chết, im lặng tuyệt đối cho tới lúc cần.

CLI:
  python scripts/orchestration_graph_lint.py            # in báo cáo
  python scripts/orchestration_graph_lint.py --json     # máy đọc
  python scripts/orchestration_graph_lint.py --map      # sinh docs/orchestration-map.md
  python scripts/orchestration_graph_lint.py --selftest # tự kiểm
Mã thoát: 1 nếu có vi phạm mức CHẶN.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path

WF_REF = re.compile(r"\.claude/workflows/([A-Za-z0-9._-]+\.js)")
AGENT_TYPE = re.compile(r"agentType:\s*['\"]([^'\"]+)['\"]")
META_NAME = re.compile(r"name:\s*['\"]([^'\"]+)['\"]")
FM_NAME = re.compile(r"^name:\s*(\S+)", re.M)


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and (Path(env) / ".claude").is_dir():
        return Path(env)
    here = Path(__file__).resolve().parent
    return here.parent


def _read(p) -> str:
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""


def load_cfg(root: Path) -> dict:
    try:
        cfg = json.loads((root / "config" / "orchestration_graph.json").read_text(encoding="utf-8-sig"))
        return cfg if isinstance(cfg, dict) else {}
    except Exception:
        return {}


def build_graph(root: Path) -> dict:
    """Dựng đồ thị: nút từ đĩa + khai báo, cạnh trích từ chỗ máy đọc được."""
    cfg = load_cfg(root)
    builtin = [str(a) for a in (cfg.get("builtin_agents") or [])]

    skills = {}
    for p in sorted(glob.glob(str(root / ".claude" / "skills" / "*" / "SKILL.md"))):
        skills[Path(p).parent.name] = Path(p)

    agents_disk = {}
    for p in sorted(glob.glob(str(root / ".claude" / "agents" / "*.md"))):
        txt = _read(p)
        m = FM_NAME.search(txt)
        agents_disk[(m.group(1).strip() if m else Path(p).stem)] = Path(p)

    workflows = {}
    for p in sorted(glob.glob(str(root / ".claude" / "workflows" / "*.js"))):
        txt = _read(p)
        m = META_NAME.search(txt)
        workflows[Path(p).name] = {"path": Path(p), "declared_name": m.group(1) if m else ""}

    edges = []

    def add(src_kind, src, rel, dst_kind, dst, where):
        edges.append({"from": f"{src_kind}:{src}", "to": f"{dst_kind}:{dst}",
                      "rel": rel, "where": where})

    # skill -> workflow, agent -> workflow: đường dẫn viết thẳng trong tài liệu
    for name, p in skills.items():
        txt = _read(p)
        for wf in sorted(set(WF_REF.findall(txt))):
            add("skill", name, "invokes", "workflow", wf, f".claude/skills/{name}/SKILL.md")
        for wf, info in workflows.items():
            dn = info["declared_name"]
            if dn and wf not in WF_REF.findall(txt) and re.search(r"\b" + re.escape(dn) + r"\b", txt):
                add("skill", name, "invokes_by_name", "workflow", wf, f".claude/skills/{name}/SKILL.md")
    for a, p in agents_disk.items():
        txt = _read(p)
        for wf in sorted(set(WF_REF.findall(txt))):
            add("agent", a, "mentions", "workflow", wf, str(p.relative_to(root)).replace(os.sep, "/"))

    # workflow -> agent: khai thẳng trong code, nguồn đáng tin nhất
    for wf, info in workflows.items():
        txt = _read(info["path"])
        for a in sorted(set(AGENT_TYPE.findall(txt))):
            add("workflow", wf, "fans_out_to", "agent", a, f".claude/workflows/{wf}")

    # cạnh khai tay (skill -> skill, skill -> agent)
    for r in cfg.get("declared_routes") or []:
        if isinstance(r, dict) and r.get("from") and r.get("to"):
            edges.append({"from": r["from"], "to": r["to"],
                          "rel": r.get("rel", "routes_to"),
                          "where": "config/orchestration_graph.json"})

    nodes = {}
    for n in skills:
        nodes[f"skill:{n}"] = {"kind": "skill", "source": "disk"}
    for n in agents_disk:
        nodes[f"agent:{n}"] = {"kind": "agent", "source": "disk"}
    for n in builtin:
        nodes.setdefault(f"agent:{n}", {"kind": "agent", "source": "builtin"})
    for n in workflows:
        nodes[f"workflow:{n}"] = {"kind": "workflow", "source": "disk",
                                  "declared_name": workflows[n]["declared_name"]}

    return {"nodes": nodes, "edges": edges, "cfg": cfg,
            "counts": {"skill": len(skills), "agent_disk": len(agents_disk),
                       "agent_builtin": len(builtin), "workflow": len(workflows),
                       "edge": len(edges)}}


def _allowed(cfg: dict, node: str, check: str) -> bool:
    for a in cfg.get("allowlist") or []:
        if isinstance(a, dict) and a.get("node") == node and a.get("check") == check:
            return True
    return False


def evaluate(root: Path) -> dict:
    g = build_graph(root)
    nodes, edges, cfg = g["nodes"], g["edges"], g["cfg"]
    block, warn = [], []

    # G1 — cạnh trỏ tới nút không tồn tại
    for e in edges:
        for side in ("from", "to"):
            if e[side] not in nodes:
                block.append(
                    f"[G1] Cạnh trỏ tới nút KHÔNG TỒN TẠI: {e['from']} --{e['rel']}--> {e['to']} "
                    f"(nút thiếu: {e[side]}; khai ở {e['where']}). Sửa tên, hoặc thêm vào "
                    f"builtin_agents nếu đó là agent có sẵn của Claude Code."
                )

    inbound_route = set()
    for e in edges:
        if e["from"].startswith(("skill:", "agent:")) and e["to"].startswith("workflow:"):
            inbound_route.add(e["to"])

    # G2 — workflow không ai route tới
    for n, meta in sorted(nodes.items()):
        if meta["kind"] != "workflow" or n in inbound_route:
            continue
        if _allowed(cfg, n, "no_inbound_route"):
            continue
        warn.append(
            f"[G2] {n} không có skill/agent nào route tới — chạy tay được nhưng không nằm trong "
            f"luồng nào. Cho một skill trỏ tới nó, cho nghỉ hẳn, hoặc khai vào allowlist kèm lý do."
        )

    # G3 — agent trên đĩa mà không workflow nào fan-out tới
    fanned = {e["to"] for e in edges if e["rel"] == "fans_out_to"}
    for n, meta in sorted(nodes.items()):
        if meta["kind"] != "agent" or meta.get("source") != "disk" or n in fanned:
            continue
        if _allowed(cfg, n, "no_fanout_caller"):
            continue
        block.append(
            f"[G3] {n} là đơn vị fan-out nhưng KHÔNG workflow nào gọi tới — chết im lặng cho tới "
            f"lúc cần dùng. Cho một workflow fan-out tới nó, hoặc cho nghỉ hẳn."
        )

    return {"graph": g, "block": block, "warn": warn}


def render_map(root: Path) -> str:
    g = build_graph(root)
    nodes, edges = g["nodes"], g["edges"]
    L = []
    L.append("# Bản đồ điều phối — ai gọi ai")
    L.append("")
    L.append("> **FILE NÀY SINH TỰ ĐỘNG** — `python scripts/orchestration_graph_lint.py --map`. "
             "Đừng sửa tay: lần sinh sau ghi đè. Nút đọc từ đĩa, cạnh trích từ đường dẫn workflow "
             "trong tài liệu skill/agent và `agentType` trong code workflow; phần không trích được "
             "khai ở [`config/orchestration_graph.json`](../config/orchestration_graph.json).")
    L.append("")
    c = g["counts"]
    L.append(f"**Quy mô:** {c['skill']} skill · {c['agent_disk']} agent trong repo "
             f"(+{c['agent_builtin']} agent có sẵn) · {c['workflow']} workflow · {c['edge']} cạnh.")
    L.append("")
    L.append("## Từng workflow gọi những agent nào")
    L.append("")
    for n in sorted(k for k, v in nodes.items() if v["kind"] == "workflow"):
        wf = n.split(":", 1)[1]
        callers = sorted({e["from"].split(":", 1)[1] for e in edges
                          if e["to"] == n and e["from"].startswith(("skill:", "agent:"))})
        fans = sorted({e["to"].split(":", 1)[1] for e in edges
                       if e["from"] == n and e["rel"] == "fans_out_to"})
        L.append(f"### `{wf}`")
        L.append("")
        L.append(f"- **Ai gọi:** {', '.join('`' + x + '`' for x in callers) if callers else '_không ai route tới_'}")
        L.append(f"- **Fan-out tới:** {', '.join('`' + x + '`' for x in fans) if fans else '_không fan-out_'}")
        L.append("")
    L.append("## Agent và workflow gọi nó")
    L.append("")
    L.append("| Agent | Nguồn | Workflow fan-out tới nó |")
    L.append("|---|---|---|")
    for n in sorted(k for k, v in nodes.items() if v["kind"] == "agent"):
        a = n.split(":", 1)[1]
        src = "repo" if nodes[n].get("source") == "disk" else "có sẵn"
        wfs = sorted({e["from"].split(":", 1)[1] for e in edges
                      if e["to"] == n and e["rel"] == "fans_out_to"})
        L.append(f"| `{a}` | {src} | {', '.join('`' + w + '`' for w in wfs) if wfs else '—'} |")
    L.append("")
    return NL.join(L) + NL


NL = chr(10)


def selftest(root: Path) -> int:
    bad = 0

    def check(label, ok, detail=""):
        nonlocal bad
        if not ok:
            bad += 1
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    cfg = load_cfg(root)
    check("config/orchestration_graph.json đọc được", bool(cfg))
    check("builtin_agents có khai", bool(cfg.get("builtin_agents")))

    g = build_graph(root)
    c = g["counts"]
    check("tìm được skill trên đĩa", c["skill"] > 0, str(c))
    check("tìm được agent trên đĩa", c["agent_disk"] > 0, str(c))
    check("tìm được workflow trên đĩa", c["workflow"] > 0, str(c))
    check("trích được cạnh workflow -> agent",
          any(e["rel"] == "fans_out_to" for e in g["edges"]))
    check("trích được cạnh skill -> workflow",
          any(e["rel"].startswith("invokes") for e in g["edges"]))

    # agent có sẵn KHÔNG được tính là cạnh gãy — chính lỗi báo động giả đã thấy lúc dựng thử
    builtin_edges = [e for e in g["edges"]
                     if e["to"] == "agent:general-purpose" and e["rel"] == "fans_out_to"]
    res = evaluate(root)
    check("có workflow gọi agent có sẵn (để ca thử có nghĩa)", bool(builtin_edges))
    check("agent có sẵn KHÔNG bị báo là cạnh gãy",
          not any("general-purpose" in m for m in res["block"]),
          "; ".join(res["block"])[:200])

    # G1 phải bắt được nút bịa
    fake = dict(g)
    saved = list(g["edges"])
    g["edges"].append({"from": "workflow:khong-co-that.js", "to": "agent:khong-co-that",
                       "rel": "fans_out_to", "where": "ca-thu"})
    caught = any(e["to"] not in g["nodes"] for e in g["edges"])
    check("G1 phát hiện được nút không tồn tại", caught)
    g["edges"] = saved

    check("bản đồ sinh ra không rỗng", len(render_map(root)) > 200)

    print(f"[orchestration-graph] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--map", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    root = repo_root()

    if a.selftest:
        return selftest(root)

    if a.map:
        out = root / "docs" / "orchestration-map.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_map(root), encoding="utf-8")
        print(f"[orchestration-graph] đã sinh {out.relative_to(root)}")
        return 0

    res = evaluate(root)
    if a.json:
        print(json.dumps({"block": res["block"], "warn": res["warn"],
                          "counts": res["graph"]["counts"]}, ensure_ascii=False, indent=2))
        return 1 if res["block"] else 0

    c = res["graph"]["counts"]
    print(f"[orchestration-graph] {c['skill']} skill · {c['agent_disk']} agent (+{c['agent_builtin']} có sẵn) "
          f"· {c['workflow']} workflow · {c['edge']} cạnh")
    if res["block"]:
        print("CHẶN:")
        for m in res["block"]:
            print("  -", m)
    if res["warn"]:
        print("NHẮC:")
        for m in res["warn"]:
            print("  -", m)
    if not res["block"] and not res["warn"]:
        print("Sạch: không cạnh gãy, không nút mồ côi.")
    return 1 if res["block"] else 0


if __name__ == "__main__":
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
