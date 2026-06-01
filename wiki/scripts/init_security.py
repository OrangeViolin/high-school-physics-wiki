#!/usr/bin/env python3
"""为新建 Wiki 初始化 .claude/settings.json，包含 memex 写入保护。

用法:
  python3 init_security.py <wiki_root> [--template ref/settings.template.json]

功能:
  1. 在 <wiki_root>/.claude/settings.json 中写入 allow/deny 规则
  2. deny 规则包含 memex 路径保护，防止子 wiki 误写 memex 目录
  3. 生成 PreToolUse hook，拦截 Edit/Write 操作越界到项目目录之外
  4. 如果已有 settings.json，合并新增规则（不覆盖已有配置）
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

_MEMEX = Path(__file__).resolve().parents[2]

# 默认 deny 规则（所有 wiki 通用安全基线）
DEFAULT_DENY = [
    # --- Git 安全操作（禁止破坏性 git 命令）---
    # 禁止所有直接 git commit（授权提交须走 wiki/scripts/wiki_commit.sh）
    "Bash(git commit*)",
    "Bash(git push --force*)",
    "Bash(git push -f*)",
    "Bash(git reset --hard*)",
    # git checkout -- <file>：会覆盖工作区文件
    "Bash(git checkout --*)",
    # git checkout <commit> -- <file>：同样会覆盖工作区文件
    "Bash(git checkout * -- *)",
    "Bash(git restore*)",
    "Bash(git add -A*)",
    "Bash(git add .)",
    "Bash(git add --all*)",

    # --- Memex 写入保护（子 wiki 禁止操作 memex 仓库）---
    # 精确拦截写入操作，不拦截只读命令（find/ls/grep/cat 等）
    # 通过 $MEMEX_ROOT 环境变量引用
    "Bash(*$MEMEX_ROOT* > *)",
    "Bash(*$MEMEX_ROOT* >> *)",
    # 通过 ~/memex symlink 引用
    "Bash(*~/memex* > *)",
    "Bash(*~/memex* >> *)",
    # 写入命令
    "Bash(cp * *memex*)",
    "Bash(mv * *memex*)",
    "Bash(rm *memex*)",
    "Bash(mkdir *memex*)",
    "Bash(touch *memex*)",
    "Bash(chmod *memex*)",
    # 破坏性 git 操作
    "Bash(git -C *memex* commit*)",
    "Bash(git -C *memex* push*)",
    "Bash(git -C *memex* reset*)",

    # --- Python 脚本通过文件 API 写入 memex（绕过 shell 原生规则的补丁）---
    "Bash(python* *open* *memex* *'w'*)",
    "Bash(python* *open* *memex* *'a'*)",
]

# 默认 allow 规则（通用操作，各 wiki 按需扩展）
DEFAULT_ALLOW = [
    "Bash(git status)",
    "Bash(git log*)",
    "Bash(git diff*)",
    "Bash(git show*)",
    "Bash(git add wiki/public*)",
    "Bash(python3 wiki/scripts/build_registry.py*)",
    "Bash(bash wiki/scripts/wiki_commit.sh*)",
    "Bash(bash wiki/scripts/skill_commit.sh*)",
    "Bash(bash wiki/scripts/publish.sh)",
    "Bash(python3 wiki/scripts/butler/discover_by_broken_link.py*)",
    "Bash(python3 wiki/scripts/butler/corpus_search.py*)",
    "Bash(python3 wiki/scripts/butler/record_action.py*)",
    "Bash(cat wiki/logs/butler/*)",
    # memex 共享脚本调用（只读执行，不写入 memex；使用 $MEMEX_ROOT 保证跨机可移植）
    'Bash(python3 "$MEMEX_ROOT/wiki/scripts/add_page.py"*)',
    'Bash(python3 "$MEMEX_ROOT/wiki/scripts/edit_page.py"*)',
    'Bash(bash "$MEMEX_ROOT/wiki/wiki.sh"*)',
]


def merge_list(existing: list, defaults: list) -> list:
    """合并已有列表与默认列表，保持顺序、去重。"""
    seen = set(existing)
    result = list(existing)
    for item in defaults:
        if item not in seen:
            result.append(item)
            seen.add(item)
    return result


SCRIPT_DIR = Path(__file__).resolve().parent
HOOK_SOURCE = SCRIPT_DIR / "hook_restrict_to_project.py"

# PreToolUse hook 注册配置（使用 $CLAUDE_PROJECT_DIR 保证跨机可移植）
HOOK_REGISTRATION = {
    "matcher": "Edit|Write|NotebookEdit|Bash",
    "hooks": [
        {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/restrict_to_project.py\"",
        }
    ],
}


def _has_absolute_path_issue(content: str) -> list[str]:
    """检查 settings.json 内容中的可移植性问题。"""
    issues: list[str] = []
    # 检查常见的硬编码绝对路径前缀
    for prefix in ["/Users/", "/home/", "C:\\", "\\private\\var\\"]:
        if prefix in content:
            lines = [l.strip() for l in content.split('\n') if prefix in l]
            for line in lines:
                issues.append(f"包含硬编码路径前缀 {prefix}: {line}")
    return issues


def install_hook_script(wiki_root: Path) -> Path | None:
    """将 hook 脚本安装到 <wiki_root>/.claude/hooks/restrict_to_project.py。"""
    if not HOOK_SOURCE.exists():
        print(f"⚠️ hook 源脚本不存在: {HOOK_SOURCE}，跳过 hook 安装", file=sys.stderr)
        return None

    hook_dir = wiki_root / ".claude" / "hooks"
    hook_dir.mkdir(parents=True, exist_ok=True)
    dest = hook_dir / "restrict_to_project.py"

    if dest.exists():
        if dest.read_bytes() == HOOK_SOURCE.read_bytes():
            return dest

    shutil.copy2(HOOK_SOURCE, dest)
    dest.chmod(0o755)
    return dest


def init_settings(wiki_root: Path, template_path: Path | None = None,
                  no_hook: bool = False):
    """初始化或更新 wiki 的 .claude/settings.json。"""
    settings_file = wiki_root / ".claude" / "settings.json"
    settings_file.parent.mkdir(parents=True, exist_ok=True)

    if settings_file.exists():
        with open(settings_file) as f:
            config = json.load(f)
    elif template_path and template_path.exists():
        with open(template_path) as f:
            config = json.load(f)
    else:
        config = {}

    perms = config.setdefault("permissions", {})
    perms["deny"] = merge_list(perms.get("deny", []), DEFAULT_DENY)
    perms["allow"] = merge_list(perms.get("allow", []), DEFAULT_ALLOW)

    if not no_hook:
        hooks = config.setdefault("hooks", {})
        pre_tool = hooks.setdefault("PreToolUse", [])

        already_registered = any(
            entry.get("hooks") == HOOK_REGISTRATION["hooks"]
            and HOOK_REGISTRATION["matcher"] in entry.get("matcher", "")
            for entry in pre_tool
        )
        if not already_registered:
            pre_tool.append(HOOK_REGISTRATION)

    content = json.dumps(config, indent=2, ensure_ascii=False) + "\n"

    # 可移植性自检（RFC-liangjing-0015）：写入前检查硬编码绝对路径
    portability_issues = _has_absolute_path_issue(content)
    if portability_issues:
        print("❌ settings.json 包含硬编码绝对路径（跨机不可移植）：", file=sys.stderr)
        for issue in portability_issues:
            print(f"   {issue}", file=sys.stderr)
        sys.exit(1)

    with open(settings_file, "w") as f:
        f.write(content)

    return settings_file


def print_report(settings_file: Path, hook_dest: Path | None = None):
    """输出初始化报告。"""
    print(f"✅ 安全配置已写入: {settings_file}")
    print()
    with open(settings_file) as f:
        config = json.load(f)
    deny = config.get("permissions", {}).get("deny", [])
    memex_denies = [d for d in deny if any(
        kw in d for kw in ["MEMEX_ROOT", "memex", "~/memex", "rm *memex", "cp * *memex"]
    )]
    print(f"📋 Memex 保护规则: {len(memex_denies)} 条")
    for d in memex_denies:
        print(f"   🔒 {d}")
    print(f"\n📋 总计 deny: {len(deny)} 条, allow: {len(config.get('permissions', {}).get('allow', []))} 条")

    if hook_dest:
        hooks = config.get("hooks", {})
        hook_count = len(hooks.get("PreToolUse", []))
        print(f"\n🔌 PreToolUse hook: {hook_count} 条已注册 ({hook_dest})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 init_security.py <wiki_root> [--template <path>] [--no-hook]")
        sys.exit(1)

    wiki_root = Path(sys.argv[1]).resolve()
    template_path = None
    no_hook = "--no-hook" in sys.argv
    if "--template" in sys.argv:
        idx = sys.argv.index("--template")
        if idx + 1 < len(sys.argv):
            template_path = Path(sys.argv[idx + 1])

    if not wiki_root.is_dir():
        print(f"❌ 目录不存在: {wiki_root}")
        sys.exit(1)

    settings_file = init_settings(wiki_root, template_path, no_hook=no_hook)

    hook_dest = None
    if not no_hook:
        hook_dest = install_hook_script(wiki_root)

    print_report(settings_file, hook_dest)
