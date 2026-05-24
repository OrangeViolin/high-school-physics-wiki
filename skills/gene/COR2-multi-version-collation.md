---
name: COR2-multi-version-collation
group: COR
description: 多版本互校——对照多个权威版本确定定本文字。当底本与异体字/通假字/疑难处存疑时，参照多个校对版本进行考订。
wu: 50
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# COR2: 多版本互校

对照多个权威版本（简体底本、繁体正文、维基文库、四库版等）进行文字考订，确定定本。

## 输入
- 存疑的原始底本字符位置
- 多版本语料库（维基/四库/繁体等）

## 输出
- 定本修改决定
- 派生文件系统同步（底本、标注文件、展示用定本）

## 适用范围
- **scope: classical-chinese** — 古籍校勘，需要多版本对照
