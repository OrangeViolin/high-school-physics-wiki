#!/usr/bin/env python3
"""
[步骤3] 应用 Claude 的判断 —— 读取 pairs_done.json，更新 TrueSkill 评分，输出当前排序。

pairs_done.json 格式（由 Claude 写出）:
  {"verdicts":[{"id":0,"winner":"A"}, {"id":1,"winner":"B"}, {"id":2,"winner":"tie"}, ...]}
  winner 是相对 pairs_todo.json 里呈现的 A/B（本脚本会自动还原 swap）。

用法:
  python apply.py            # 默认读 pairs_todo.json + pairs_done.json
"""
import sys, os, json, math
import trueskill

ENV = trueskill.TrueSkill(draw_probability=0.10)

def conservative(r): return r.mu - 3*r.sigma

def main():
    todo = json.load(open("pairs_todo.json", encoding="utf-8"))
    done = json.load(open("pairs_done.json", encoding="utf-8"))
    items_file = todo["items_file"]
    prog = items_file + ".progress.json"

    d = json.load(open(prog, encoding="utf-8"))
    ratings = {it: ENV.create_rating(mu=mu, sigma=s) for it,(mu,s) in d["ratings"].items()}
    asked = {frozenset(k) for k in d["asked"]}
    history = [tuple(h) for h in d["history"]]

    by_id = {p["id"]: p for p in todo["pairs"]}
    verdict_map = {v["id"]: v["winner"].strip().upper() for v in done["verdicts"]}

    applied = 0
    for pid, p in by_id.items():
        if pid not in verdict_map: continue
        a, b = p["_orig"]                       # 真实顺序
        shown = verdict_map[pid]                # 'A'/'B'/'TIE' 相对呈现顺序
        swap = p["_swap"]
        if shown == "TIE":
            ratings[a], ratings[b] = ENV.rate_1vs1(ratings[a], ratings[b], drawn=True)
            history.append((a, b, "tie"))
        else:
            # 把呈现的 A/B 还原成真实 a/b
            if shown == "A":
                win = b if swap else a
            else:
                win = a if swap else b
            los = b if win == a else a
            ratings[win], ratings[los] = ENV.rate_1vs1(ratings[win], ratings[los])
            history.append((win, los))
        asked.add(frozenset((a, b)))
        applied += 1

    json.dump({"ratings":{it:[r.mu,r.sigma] for it,r in ratings.items()},
               "asked":[list(k) for k in asked], "history":history},
              open(prog,"w",encoding="utf-8"), ensure_ascii=False, indent=1)

    items = list(ratings.keys())
    n = len(items); max_pairs = n*(n-1)//2
    order = sorted(items, key=lambda it: conservative(ratings[it]), reverse=True)
    sigmax = max(r.sigma for r in ratings.values())

    print(f"本批应用 {applied} 个判断 · 累计 {len(history)} 次 · "
          f"已判 {len(asked)}/{max_pairs} · σmax={sigmax:.2f}\n")
    print("当前排序：")
    for rk, it in enumerate(order, 1):
        r = ratings[it]
        print(f"{rk:3d}. {it:<28} 分={conservative(r):6.2f} (μ={r.mu:.1f} σ={r.sigma:.1f})")

    # 纯文本排序
    out = items_file + ".ranked.txt"
    with open(out,"w",encoding="utf-8") as f:
        for rk,it in enumerate(order,1):
            f.write(f"{rk}\t{it}\t{conservative(ratings[it]):.2f}\n")

    if sigmax < ENV.sigma*0.30 and len(history) >= 6*n:
        print(f"\n✦ 排序已较稳定（σmax<{ENV.sigma*0.30:.1f}）。可以停了，或再跑一批提升精度。")
    else:
        print(f"\n未收敛。再跑一批：python gen_pairs.py {items_file} --batch 40，然后让 Claude 重新判断。")
    print(f"排序已存到 {out}")

if __name__ == "__main__":
    main()
