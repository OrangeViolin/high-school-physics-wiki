#!/usr/bin/env python3
"""
LLM 评判的成对比较排序 CLI（全自动，无需人工）

每对元素交给 Claude 判断"哪个更 <criterion>"，用 TrueSkill 增量评分、
主动挑对，跑满固定预算后输出排序。

特性:
  - 固定预算: 总比较数 = budget_per_item × N
  - 主动挑对: 优先比较"最难分辨且最不确定"的对
  - 位置偏见消除: 每次随机交换 A/B 呈现顺序
  - 并发: 多线程并行调用 API（默认 8）
  - 断点续跑: --resume 从存档继续
  - JSON 强制输出 + 重试

依赖: pip install anthropic trueskill
环境: export ANTHROPIC_API_KEY=sk-...

用法:
  python llm_rank.py items.txt --criterion "更有名" --budget 15
  python llm_rank.py items.txt -c "更有趣" -b 20 --concurrency 12 --model claude-opus-4-7
  python llm_rank.py items.txt --resume
"""

import os
import sys
import json
import math
import random
import argparse
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

import trueskill

try:
    import anthropic
except ImportError:
    sys.exit("缺少依赖：pip install anthropic")

# ----------------------------- TrueSkill -----------------------------
ENV = trueskill.TrueSkill(draw_probability=0.10)  # 允许"差不多"

SAMPLE_POOL = 600          # 每次挑对时的随机候选数
DEFAULT_MODEL = "claude-sonnet-4-6"

# ----------------------------- 信息量 --------------------------------
def informativeness(env, ra, rb):
    denom = math.sqrt(2 * env.beta**2 + ra.sigma**2 + rb.sigma**2)
    p = env.cdf((ra.mu - rb.mu) / denom)
    closeness = 1.0 - abs(p - 0.5) * 2.0
    return closeness * (ra.sigma + rb.sigma)

def pick_pair(env, ratings, asked, items):
    n = len(items)
    best, best_score = None, -1.0
    for _ in range(SAMPLE_POOL):
        i, j = random.sample(range(n), 2)
        key = frozenset((items[i], items[j]))
        if key in asked:
            continue
        s = informativeness(env, ratings[items[i]], ratings[items[j]])
        if s > best_score:
            best, best_score = (items[i], items[j]), s
    return best

# ----------------------------- LLM 评判 ------------------------------
SYSTEM = (
    "你是一个严格、客观的评判者。用户会给你两个选项 A 和 B，"
    "以及一个判断标准。你只依据该标准比较，不受呈现顺序影响。"
    '只输出 JSON：{{"winner":"A"}} 或 {{"winner":"B"}} 或 {{"winner":"tie"}}，'
    "不要任何解释或额外文字。tie 仅在两者就该标准而言确实难分高下时使用。"
)

def judge(client, model, criterion, a, b, max_retries=3):
    """返回 'a' / 'b' / 'tie'。内部随机交换顺序消除位置偏见。"""
    swap = random.random() < 0.5
    shown_A, shown_B = (b, a) if swap else (a, b)
    prompt = (
        f"判断标准：{criterion}\n\n"
        f"A：{shown_A}\n"
        f"B：{shown_B}\n\n"
        f"哪个更符合“{criterion}”？只输出 JSON。"
    )
    for attempt in range(max_retries):
        try:
            msg = client.messages.create(
                model=model,
                max_tokens=20,
                system=SYSTEM,
                messages=[{"role": "user", "content": prompt}],
            )
            text = "".join(b.text for b in msg.content if b.type == "text").strip()
            text = text.replace("```json", "").replace("```", "").strip()
            verdict = json.loads(text)["winner"].strip().upper()
            if verdict == "TIE":
                return "tie"
            shown_winner = verdict  # 'A' or 'B'
            # 还原到真实的 a/b
            if shown_winner == "A":
                return "b" if swap else "a"
            elif shown_winner == "B":
                return "a" if swap else "b"
        except Exception as e:
            if attempt == max_retries - 1:
                print(f"  [警告] 判断 {a!r} vs {b!r} 失败：{e}，记为 tie")
                return "tie"
    return "tie"

# ----------------------------- 存档 ----------------------------------
def save(path, ratings, asked, history):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({
            "ratings": {it: [r.mu, r.sigma] for it, r in ratings.items()},
            "asked": [list(k) for k in asked],
            "history": history,
        }, f, ensure_ascii=False, indent=1)

def load(path, env):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    ratings = {it: env.create_rating(mu=mu, sigma=s) for it, (mu, s) in d["ratings"].items()}
    return ratings, {frozenset(k) for k in d["asked"]}, [tuple(h) for h in d["history"]]

def conservative(env, r):
    return r.mu - 3 * r.sigma

# ----------------------------- 主程序 --------------------------------
def main():
    ap = argparse.ArgumentParser(description="LLM 评判的成对比较排序")
    ap.add_argument("items_file", help="每行一个元素的文本文件")
    ap.add_argument("-c", "--criterion", default="更有趣",
                    help="判断标准，如 '更有名' / '更有趣'（默认：更有趣）")
    ap.add_argument("-b", "--budget", type=int, default=15,
                    help="每元素比较次数预算（默认 15，总比较数 = budget×N）")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"模型（默认 {DEFAULT_MODEL}）")
    ap.add_argument("--concurrency", type=int, default=8, help="并发请求数（默认 8）")
    ap.add_argument("--resume", action="store_true", help="从 .progress.json 继续")
    args = ap.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("请先设置 ANTHROPIC_API_KEY 环境变量")

    with open(args.items_file, encoding="utf-8") as f:
        items = list(dict.fromkeys(l.strip() for l in f if l.strip()))
    n = len(items)
    if n < 2:
        sys.exit("至少需要 2 个元素")

    save_path = args.items_file + ".progress.json"
    total_budget = args.budget * n
    max_pairs = n * (n - 1) // 2
    target = min(total_budget, max_pairs)

    if args.resume and os.path.exists(save_path):
        ratings, asked, history = load(save_path, ENV)
        print(f"已恢复：{len(history)} 次比较")
    else:
        ratings = {it: ENV.create_rating() for it in items}
        asked, history = set(), []

    client = anthropic.Anthropic()
    print(f"{n} 个元素 · 标准“{args.criterion}” · 预算 {target} 次比较 "
          f"· 模型 {args.model} · 并发 {args.concurrency}\n")

    lock = threading.Lock()
    done = len(history)

    def run_one(pair):
        a, b = pair
        verdict = judge(client, args.model, args.criterion, a, b)
        return pair, verdict

    # 分批：每批挑 concurrency 个互不重复的对并发判断，再统一更新评分
    try:
        while done < target:
            batch, batch_keys = [], set()
            while len(batch) < args.concurrency and len(asked) + len(batch_keys) < max_pairs:
                pair = pick_pair(ENV, ratings, asked | batch_keys, items)
                if pair is None:
                    break
                batch.append(pair)
                batch_keys.add(frozenset(pair))
            if not batch:
                break

            with ThreadPoolExecutor(max_workers=args.concurrency) as ex:
                futures = [ex.submit(run_one, p) for p in batch]
                for fut in as_completed(futures):
                    pair, verdict = fut.result()
                    a, b = pair
                    if verdict == "tie":
                        ratings[a], ratings[b] = ENV.rate_1vs1(ratings[a], ratings[b], drawn=True)
                        history.append((a, b, "tie"))
                    else:
                        win, los = (a, b) if verdict == "a" else (b, a)
                        ratings[win], ratings[los] = ENV.rate_1vs1(ratings[win], ratings[los])
                        history.append((win, los))
                    asked.add(frozenset(pair))
                    done += 1
                    # 进度条
                    bar = int(30 * done / target)
                    sys.stdout.write(
                        f"\r[{'█'*bar}{'·'*(30-bar)}] {done}/{target} "
                        f"σmax={max(r.sigma for r in ratings.values()):.2f}")
                    sys.stdout.flush()
            save(save_path, ratings, asked, history)
    except KeyboardInterrupt:
        print("\n中断，已保存进度。")

    save(save_path, ratings, asked, history)

    # 输出排序
    order = sorted(items, key=lambda it: conservative(ENV, ratings[it]), reverse=True)
    print(f"\n\n{'='*56}\n排序结果 · 标准“{args.criterion}” · 共 {len(history)} 次比较\n")
    for rk, it in enumerate(order, 1):
        r = ratings[it]
        print(f"{rk:3d}. {it:<28} μ={r.mu:6.2f} σ={r.sigma:4.2f} "
              f"分={conservative(ENV, r):6.2f}")

    # 同时存一份纯文本排序
    out_txt = args.items_file + ".ranked.txt"
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write(f"# 标准：{args.criterion} | {len(history)} 次比较\n")
        for rk, it in enumerate(order, 1):
            f.write(f"{rk}\t{it}\t{conservative(ENV, ratings[it]):.2f}\n")
    print(f"\n排序已存到 {out_txt}，进度存到 {save_path}（--resume 可续）")


if __name__ == "__main__":
    main()
