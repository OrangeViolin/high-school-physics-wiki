#!/usr/bin/env python3
"""
PreToolUse hook: 拒绝 Edit / Write / NotebookEdit 操作项目目录之外的文件，
以及 Bash 命令中对项目目录之外路径的写操作。

退出码:
  0  = 放行（路径在项目内或无写操作）
  2  = 拒绝（路径超出项目目录或检测到外部写操作）

Claude Code 规范: exit code 2 阻止工具执行，错误信息写入 stderr。

安装方式（子 wiki）:
  ln -sf $MEMEX_ROOT/wiki/hooks/restrict_to_project.py .claude/hooks/restrict_to_project.py

  在 .claude/settings.json 中配置:
  {
    "hooks": {
      "PreToolUse": [{
        "matcher": "Edit|Write|NotebookEdit|Bash",
        "hooks": [{"type": "command",
                   "command": "python3 .claude/hooks/restrict_to_project.py"}]
      }]
    }
  }

白名单扩展（不修改脚本）:
  在 .claude/settings.json 的 env 中设置:
    "RESTRICT_HOOK_ALLOWED": "/extra/path1:/extra/path2"
"""
from __future__ import annotations

import json
import os
import re
import sys

# hooks 执行时 cwd 为项目根目录——用 getcwd() 而非 __file__，
# 避免 symlink 后 realpath 解析到 memex 路径。
PROJECT_ROOT = os.path.realpath(os.getcwd())

# 例外路径白名单（这些路径下的写操作不被拦截）
_ALLOWED_PREFIXES = [
    "/tmp/",
    "/tmp",  # "/tmp" 本身也允许（如 `dd of=/tmp/foo`）
    # 放行项目 Claude 记忆目录（~/.claude/projects/<project-name>/memory/）
    os.path.join(
        os.path.expanduser("~/.claude/projects"),
        "-" + PROJECT_ROOT.strip("/").replace(os.sep, "-"),
        "memory",
    ),
]

# 通过环境变量扩展白名单（冒号分隔）
_env_extra = os.environ.get("RESTRICT_HOOK_ALLOWED", "")
if _env_extra:
    _ALLOWED_PREFIXES.extend(_env_extra.split(":"))

# Bash 写操作静态检测模式：(正则, 捕获组索引, 说明)
_WRITE_PATTERNS: list[tuple[re.Pattern, int, str]] = [
    # Python open() 写/追加模式: open('/path', 'w')  open("/path", 'a')  open('/path', 'wb')
    (re.compile(r"""open\s*\(\s*["']([^"']+)["']\s*,\s*["'][wa]"""), 1, "Python open() write/append"),
    # Shell 重定向写入: ... > /abs/path  或  ... >> /abs/path
    (re.compile(r""">>?\s+(/[^\s;|&'"\n>]+)"""), 1, "shell redirect"),
    # cp/mv 带绝对目标路径
    (re.compile(r"""\b(?:cp|mv)\s+(?:-[a-zA-Z]+\s+)*\S+\s+(/[^\s;|&]+)"""), 1, "cp/mv to external"),
    # tee 带绝对路径
    (re.compile(r"""\btee\s+(?:-[a-zA-Z]+\s+)*(/[^\s;|&]+)"""), 1, "tee to external"),
    # dd of=绝对路径
    (re.compile(r"""\bdd\b[^\n;|&]*\bof=(/[^\s;|&\n]+)"""), 1, "dd of= external"),
    # install 到绝对路径
    (re.compile(r"""\binstall\s+(?:-[a-zA-Z0-9]+\s+)*\S+\s+(/[^\s;|&]+)\s*(?:[;&|]|$)"""), 1, "install to external"),
    # Heredoc expanded command detection (detect cmd substitution in heredocs)
    (re.compile(r"""\`[^`]*open\s*\([^`]*['"]['"]\s*,\s*['"][wa]['"]"""), 1, "heredoc open() via cmd substitution"),
    # pathlib write_text/write_bytes detection
    (re.compile(r"""write_text\s*\(|write_bytes\s*\("""), None, "pathlib write via method call"),
    # Any open() call followed by write mode where path contains memex
    # (catches various pattern like open(varname, 'w') when varname references memex)
    (re.compile(r"""open\s*\([^)]*['"]w['"]"""), 1, "generic open write mode"),
    # sed -i 操作文件
    (re.compile(r"""\bsed\s+(?:-[a-zA-Z]*i[a-zA-Z]*\s+|--in-place(?:=\S+)?\s+)(?:\S+\s+)+(/[^\s;|&]+)"""), 1, "sed -i external"),
]


def _validate_gene_naming(file_path: str) -> list[str]:
    """检查基因文件命名是否符合 CONSTITUTION §3.1。返回警告列表（warn-level，不 block）。

    规则：
    1. local/gene/ 下的文件名必须匹配 LOCAL-<wiki><NN>-<slug>.md
    2. LOCAL- 前缀的文件必须位于 local/gene/ 目录下
    """
    from pathlib import PurePosixPath
    warnings = []
    p = PurePosixPath(file_path.replace("\\", "/"))
    parts = p.parts

    if p.suffix != ".md":
        return warnings
    if "gene" not in parts:
        return warnings

    filename = p.name
    in_local_gene = "local" in parts and "gene" in parts and (
        parts.index("gene") == parts.index("local") + 1
    )
    has_local_prefix = filename.startswith("LOCAL-")

    if in_local_gene and not has_local_prefix:
        warnings.append(
            f"[gene-naming] local/gene/ 下的文件必须使用 LOCAL-<wiki><NN>- 前缀，"
            f"当前文件名: {filename}。详见 CONSTITUTION §3.1"
        )
    if has_local_prefix and not in_local_gene:
        warnings.append(
            f"[gene-naming] LOCAL- 前缀的基因文件必须放在 local/gene/ 目录下，"
            f"当前路径: {file_path}。详见 CONSTITUTION §3.1"
        )

    return warnings


def _is_external(path: str) -> bool:
    if not path:
        return False
    path = os.path.expanduser(path)
    if not os.path.isabs(path):
        return False
    real = os.path.realpath(path)
    for prefix in _ALLOWED_PREFIXES:
        allowed_real = os.path.realpath(prefix)
        if real.startswith(allowed_real + os.sep) or real == allowed_real:
            return False
    return not (real.startswith(PROJECT_ROOT + os.sep) or real == PROJECT_ROOT)


def _scan_bash_writes(command: str) -> list[str]:
    violations: list[str] = []
    for pattern, group, label in _WRITE_PATTERNS:
        for m in pattern.finditer(command):
            if group is None:
                # Pure detection pattern (no path to extract) - warn even without path
                violations.append(f"{label}: detected in command")
            else:
                path = m.group(group)
                if _is_external(path):
                    violations.append(f"{label}: {path}")
    return violations


def main() -> int:
    data = json.load(sys.stdin)
    tool_input = data.get("tool_input", {})
    tool_name = data.get("tool_name", "")

    if tool_name == "Bash":
        command = tool_input.get("command", "")
        violations = _scan_bash_writes(command)
        if violations:
            print(
                "[restrict_to_project] 已拒绝 Bash 命令：检测到对项目外路径的写操作\n"
                + "\n".join(f"  {v}" for v in violations)
                + f"\n  项目目录: {PROJECT_ROOT}"
                + "\n  ⚠️ 如需修改 memex 文件，请在本 wiki 的 ref/rfc/ 目录下创建 RFC 文件，"
                + "\n    然后运行 /rfc 命令提交 issue。禁止其他任何形式的直接写入。",
                file=sys.stderr,
            )
            return 2
        return 0

    # Edit / Write / NotebookEdit：检查文件路径
    path = tool_input.get("file_path") or tool_input.get("notebook_path", "")
    if not path:
        return 0

    # 基因命名校验（warn-level，不 block）
    gene_warnings = _validate_gene_naming(path)
    if gene_warnings:
        print(
            "[restrict_to_project] 基因命名警告（操作未被阻止，请确认后继续）：\n"
            + "\n".join(f"  {w}" for w in gene_warnings),
            file=sys.stderr,
        )

    if not _is_external(path):
        return 0

    print(
        f"[restrict_to_project] 已拒绝 {tool_name}：\n"
        f"  路径: {os.path.realpath(path)}\n"
        f"  超出项目目录: {PROJECT_ROOT}"
        "\n  ⚠️ 如需修改 memex 文件，请在本 wiki 的 ref/rfc/ 目录下创建 RFC 文件，"
        "\n    然后运行 /rfc 命令提交 issue。禁止其他任何形式的直接写入。",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
