# Claude Code 内的成对比较排序 —— 工作流

由 **Claude（你，正在 Claude Code 里运行的这个）** 充当评判者，无需 API、无需 key。
脚本管评分与挑对，Claude 管判断。三个文件来回交接。

## 文件
- `gen_pairs.py` —— 主动挑出下一批要判的对，写 `pairs_todo.json`
- `apply.py` —— 读 Claude 的判断 `pairs_done.json`，更新评分，输出排序
- `<items>.progress.json` —— 评分存档（自动维护，可 `--resume` 续）
- `<items>.ranked.txt` —— 最终排序纯文本（序号 ⇥ 名字 ⇥ 分数）

## 准备
1. 建一个 `items.txt`，每行一个元素。
2. `pip install trueskill`

## 循环（每一轮）

**步骤 1 — 生成一批对**
```bash
python gen_pairs.py items.txt --batch 40
```
（元素几十个时 batch 20~40；几百个时 batch 80~150，轮数更少）

**步骤 2 — Claude 判断**（这一步由我做，你只需说“判断这一批”）
我读 `pairs_todo.json`，对每个 `{id, A, B}`，依据判断标准选 A / B / tie，
写出 `pairs_done.json`：
```json
{"verdicts":[{"id":0,"winner":"A"},{"id":1,"winner":"tie"},{"id":2,"winner":"B"}]}
```
winner 相对呈现的 A/B 即可，脚本会自动还原顺序偏置（gen 已随机交换过）。

**步骤 3 — 应用并看排序**
```bash
python apply.py
```
打印当前排序 + σmax（不确定度），并提示是否已收敛。

**重复 1–3**，直到 apply.py 提示“排序已较稳定”，或你觉得够了。

## 判断标准
标准写在你给我的指令里（如“按历史知名度”“按有趣程度”）。
我在步骤 2 对每对一致地套用同一标准。换标准就开一个新的 items 文件名重来，
避免污染同一份 progress。

## 备注
- 收敛判据：`σmax < 2.5` 且累计比较 ≥ 6×元素数 → 顶部/底部已很稳，中段相邻项可能仍抖。
- 全比较是 N(N-1)/2；主动挑对通常 6~15×N 次即可得到稳定排序，远少于全比较。
- 中途可随时停，progress 已存，下次接着 `gen_pairs.py`（它会基于现有评分继续挑新对）。
