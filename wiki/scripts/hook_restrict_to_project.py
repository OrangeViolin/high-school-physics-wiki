#!/usr/bin/env python3
"""
PreToolUse hook: 拒绝 Edit / Write / NotebookEdit 操作项目目录之外的文件。

由 init_security.py 生成到 <wiki_root>/.claude/hooks/restrict_to_project.py。

退出码:
  0  = 放行（路径在项目内或空路径）
  2  = 拒绝（路径超出项目目录）

Claude Code 规范: exit code 2 阻止工具执行，错误信息写入 stderr。
"""
from __future__ import annotations

import json
import os
import sys

PROJECT_ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), "..", ".."))


def main() -> int:
    data = json.load(sys.stdin)
    tool_input = data.get("tool_input", {})
    tool_name = data.get("tool_name", "Edit/Write")
    path = tool_input.get("file_path") or tool_input.get("notebook_path", "")

    if not path:
        return 0

    real_path = os.path.realpath(path)
    if not real_path.startswith(PROJECT_ROOT + os.sep) and real_path != PROJECT_ROOT:
        print(
            f"[restrict_to_project] 已拒绝 {tool_name}：\n"
            f"  路径: {real_path}\n"
            f"  超出项目目录: {PROJECT_ROOT}",
            file=sys.stderr,
        )
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
