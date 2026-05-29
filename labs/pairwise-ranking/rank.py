#!/usr/bin/env python3
"""
交互式成对比较排序工具
- TrueSkill 评分：每个元素维护 (mu, sigma)，击败强者贡献更大，自动抗噪
- 主动挑对：优先问"难分辨且不确定"的对，最大化每次提问的信息量
- 收敛判据：当排序顶部/全局足够稳定时建议停止
- 支持 --resume 从存档继续，随时 Ctrl-C 退出会保存进度

用法:
    python rank.py items.txt              # items.txt 每行一个元素
    python rank.py items.txt --resume     # 继续上次进度
"""

import sys
import json
import math
import random
import argparse
from itertools import combinations

import trueskill

# ----------------------------- 参数 -----------------------------
# TrueSkill 环境。beta 控制"实力差多大算一档"，tau 是每次比较后注入的
# 不确定性（防止 sigma 收敛到 0 而卡死）。draw_probability=0 因为我们
# 强制用户二选一（也可加入"差不多"选项，见下方注释）。
ENV = trueskill.TrueSkill(draw_probability=0.0)

# 候选对采样：每轮从所有未问过的对里随机抽 SAMPLE_POOL 个，
# 在其中挑信息量最高的那对去问。避免每轮扫全部 N(N-1)/2 对。
SAMPLE_POOL = 400

# 收敛：当"已问比较数 / 元素数"超过该值后才开始检查停止条件
MIN_COMPARISONS_PER_ITEM = 6


# ------------------------- 信息量评分 ---------------------------
def pair_informativeness(env, ra, rb):
    """
    一对元素的"值得问"程度。两个因素：
      1. mu 越接近 -> 越难分辨 -> 结果信息量越大
      2. sigma 越大 -> 越不确定 -> 越需要更多数据
    用胜率接近 0.5 的程度衡量"难分辨"，乘以总不确定性。
    """
    # 期望胜率（TrueSkill 的胜率公式）
    delta_mu = ra.mu - rb.mu
    denom = math.sqrt(2 * (env.beta ** 2) + ra.sigma ** 2 + rb.sigma ** 2)
    p = env.cdf(delta_mu / denom)          # P(a 胜 b)
    closeness = 1.0 - abs(p - 0.5) * 2     # 1=五五开, 0=毫无悬念
    uncertainty = ra.sigma + rb.sigma
    return closeness * uncertainty


def pick_pair(env, ratings, asked, items):
    """从随机候选池里挑信息量最高、且没问过的一对。"""
    n = len(items)
    best, best_score = None, -1.0
    tried = 0
    # 随机采样若干对，挑最佳
    while tried < SAMPLE_POOL:
        i, j = random.sample(range(n), 2)
        key = frozenset((items[i], items[j]))
        if key in asked:
            tried += 1
            continue
        score = pair_informativeness(env, ratings[items[i]], ratings[items[j]])
        if score > best_score:
            best, best_score = (items[i], items[j]), score
        tried += 1
    return best


# --------------------------- 收敛判据 ---------------------------
def max_sigma(ratings):
    return max(r.sigma for r in ratings.values())


def conservative_score(env, r):
    """保守分数 mu - 3*sigma：宁可低估，排序更稳。"""
    return r.mu - 3 * r.sigma


def ranking(env, ratings, items):
    return sorted(items, key=lambda it: conservative_score(env, ratings[it]),
                  reverse=True)


def print_ranking(env, ratings, items, n_comparisons, top=None):
    order = ranking(env, ratings, items)
    if top:
        order = order[:top]
    print("\n" + "=" * 50)
    print(f"当前排序快照（已比较 {n_comparisons} 次）：\n")
    for rank, it in enumerate(order, 1):
        r = ratings[it]
        print(f"{rank:3d}. {it:<30} "
              f"mu={r.mu:6.2f}  sigma={r.sigma:4.2f}  "
              f"分={conservative_score(env, r):6.2f}")
    print("=" * 50 + "\n")


# ----------------------------- 存档 -----------------------------
def save(path, ratings, asked, history):
    data = {
        "ratings": {it: [r.mu, r.sigma] for it, r in ratings.items()},
        "asked": [list(k) for k in asked],
        "history": history,   # [(winner, loser), ...]
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def load(path, env):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    ratings = {it: env.create_rating(mu=mu, sigma=sig)
               for it, (mu, sig) in data["ratings"].items()}
    asked = {frozenset(k) for k in data["asked"]}
    history = [tuple(h) for h in data["history"]]
    return ratings, asked, history


# ----------------------------- 主循环 ---------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items_file", help="每行一个元素的文本文件")
    ap.add_argument("--resume", action="store_true", help="从 .progress.json 继续")
    args = ap.parse_args()

    with open(args.items_file, encoding="utf-8") as f:
        items = [line.strip() for line in f if line.strip()]
    items = list(dict.fromkeys(items))   # 去重保序
    n = len(items)
    if n < 2:
        print("至少需要 2 个元素"); sys.exit(1)

    save_path = args.items_file + ".progress.json"

    if args.resume:
        ratings, asked, history = load(save_path, ENV)
        print(f"已恢复：{len(history)} 次比较\n")
    else:
        ratings = {it: ENV.create_rating() for it in items}
        asked = set()
        history = []

    total_pairs = n * (n - 1) // 2
    print(f"{n} 个元素，全比较需 {total_pairs} 次。")
    print("每次选更有趣的：输入 1 或 2；r=看当前排序，s=跳过这对，q=退出并保存。\n")

    try:
        while True:
            pair = pick_pair(ENV, ratings, asked, items)
            if pair is None:
                print("所有对都问过了。"); break
            a, b = pair

            # 同一对题反复接收输入，直到给出 1/2/s（r 看排序不换题）
            while True:
                print(f"[已问 {len(history)}]  哪个更有趣？")
                print(f"  1) {a}")
                print(f"  2) {b}")
                ans = input("> ").strip().lower()

                if ans == "q":
                    raise KeyboardInterrupt
                if ans == "r":
                    print_ranking(ENV, ratings, items, len(history))
                    continue          # 看完排序，继续问同一对
                if ans == "s":
                    asked.add(frozenset((a, b)))
                    break             # 跳过这对，外层换新题
                if ans not in ("1", "2"):
                    print("请输入 1 / 2 / r / s / q\n"); continue

                winner, loser = (a, b) if ans == "1" else (b, a)
                ratings[winner], ratings[loser] = ENV.rate_1vs1(
                    ratings[winner], ratings[loser])
                asked.add(frozenset((a, b)))
                history.append((winner, loser))
                save(save_path, ratings, asked, history)
                break                 # 答完，外层换新题

            # 收敛检查
            if len(history) >= MIN_COMPARISONS_PER_ITEM * n:
                ms = max_sigma(ratings)
                if ms < ENV.sigma * 0.30:   # 不确定性已降到初始的 30% 以下
                    print(f"\n排序已较稳定（max sigma={ms:.2f}）。"
                          f"继续问可提升精度，或输入 q 结束。\n")
            print()
    except (KeyboardInterrupt, EOFError):
        print("\n中断，保存中…")

    save(save_path, ratings, asked, history)

    # 输出最终排序
    print("\n" + "=" * 50)
    print(f"排序结果（共 {len(history)} 次比较）：\n")
    for rank, it in enumerate(ranking(ENV, ratings, items), 1):
        r = ratings[it]
        print(f"{rank:3d}. {it:<30} "
              f"mu={r.mu:6.2f}  sigma={r.sigma:4.2f}  "
              f"分={conservative_score(ENV, r):6.2f}")
    print(f"\n进度已存到 {save_path}（--resume 可继续）")


if __name__ == "__main__":
    main()
