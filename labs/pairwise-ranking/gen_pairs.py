#!/usr/bin/env python3
"""
[步骤1] 生成下一批要判断的对 —— 主动挑对，写成 pairs_todo.json 供 Claude 评判。

用法:
  python gen_pairs.py items.txt --batch 40           # 首次，生成 40 对
  python gen_pairs.py items.txt --batch 40            # 之后再跑会基于已有评分挑新对

它读取 <items>.progress.json（若存在）里的当前评分，挑出信息量最高、
尚未判过的若干对，写到 pairs_todo.json。
"""
import sys, os, json, math, random, argparse
import trueskill

ENV = trueskill.TrueSkill(draw_probability=0.10)
SAMPLE_POOL = 800

def info(env, ra, rb):
    denom = math.sqrt(2*env.beta**2 + ra.sigma**2 + rb.sigma**2)
    p = env.cdf((ra.mu - rb.mu)/denom)
    return (1 - abs(p-0.5)*2) * (ra.sigma + rb.sigma)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items_file")
    ap.add_argument("--batch", type=int, default=40, help="本批生成多少对")
    args = ap.parse_args()

    items = list(dict.fromkeys(l.strip() for l in open(args.items_file, encoding="utf-8") if l.strip()))
    n = len(items)
    prog = args.items_file + ".progress.json"

    if os.path.exists(prog):
        d = json.load(open(prog, encoding="utf-8"))
        ratings = {it: ENV.create_rating(mu=mu, sigma=s) for it,(mu,s) in d["ratings"].items()}
        asked = {frozenset(k) for k in d["asked"]}
    else:
        ratings = {it: ENV.create_rating() for it in items}
        asked = set()
        # 初始化空进度
        json.dump({"ratings":{it:[r.mu,r.sigma] for it,r in ratings.items()},
                   "asked":[], "history":[]},
                  open(prog,"w",encoding="utf-8"), ensure_ascii=False, indent=1)

    max_pairs = n*(n-1)//2
    if len(asked) >= max_pairs:
        print("所有对都判过了。"); return

    # 挑 batch 个信息量最高、未判过、本批内不重复的对
    chosen, chosen_keys = [], set()
    pool = []
    for _ in range(SAMPLE_POOL):
        i,j = random.sample(range(n),2)
        k = frozenset((items[i],items[j]))
        if k in asked or k in chosen_keys: continue
        pool.append((info(ENV,ratings[items[i]],ratings[items[j]]), items[i], items[j], k))
    pool.sort(key=lambda x:-x[0])
    for _,a,b,k in pool:
        if k in chosen_keys: continue
        chosen.append([a,b]); chosen_keys.add(k)
        if len(chosen) >= args.batch: break

    # 随机交换呈现顺序，消除位置偏见（记录原始顺序以便还原）
    todo = []
    for a,b in chosen:
        swap = random.random()<0.5
        todo.append({"id":len(todo),
                     "A": b if swap else a,
                     "B": a if swap else b,
                     "_orig":[a,b], "_swap":swap})

    json.dump({"items_file":args.items_file, "pairs":todo},
              open("pairs_todo.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"已生成 {len(todo)} 对到 pairs_todo.json")
    print(f"（已判 {len(asked)}/{max_pairs}）")
    print("\n下一步：请 Claude 读取 pairs_todo.json，对每一对判断并写出 pairs_done.json")

if __name__ == "__main__":
    main()
