"""test_hook_restrict.py — hook_restrict_to_project.py 测试。

重点验证：
  - 项目目录内的路径放行
  - /tmp 与 /var/tmp 作为系统临时区被允许
  - 其他外部路径（/etc、/var/log、其他项目）被拒绝
  - Bash 写操作扫描准确（重定向、cp/mv、tee、dd、sed -i、Python open）
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from hook_restrict_to_project import _is_external, _scan_bash_writes


# ── _is_external ─────────────────────────────────────────────────────────────

def test_is_external_empty():
    assert _is_external("") is False


def test_is_external_relative():
    """相对路径假定在项目内，不算 external。"""
    assert _is_external("foo/bar.md") is False
    assert _is_external("./x") is False


def test_is_external_project_internal():
    """项目目录内绝对路径放行。"""
    proj_root = Path(__file__).resolve().parents[2]
    assert _is_external(str(proj_root / "wiki" / "scripts" / "x.py")) is False
    assert _is_external(str(proj_root)) is False


def test_is_external_tmp_allowed():
    """/tmp 与 /var/tmp 作为系统临时区被允许。"""
    assert _is_external("/tmp/x.txt") is False
    assert _is_external("/tmp/gitmsg_abc123") is False
    assert _is_external("/tmp/subdir/deep/file") is False
    assert _is_external("/var/tmp/foo") is False


def test_is_external_other_system_paths_rejected():
    """其他系统路径仍然被拒。"""
    assert _is_external("/etc/passwd") is True
    assert _is_external("/var/log/syslog") is True
    assert _is_external("/usr/bin/python") is True
    assert _is_external("/home/baojie/work/other-project/file") is True


# ── _scan_bash_writes：放行 ─────────────────────────────────────────────────

def test_scan_redirect_to_tmp_allowed():
    assert _scan_bash_writes("echo hello > /tmp/foo") == []
    assert _scan_bash_writes("cat data >> /tmp/log") == []


def test_scan_gitmsg_tmp_pattern_allowed():
    """常见 commit message 暂存模式：git commit -F /tmp/gitmsg_*。"""
    assert _scan_bash_writes("git commit -F /tmp/gitmsg_xyz") == []


def test_scan_cp_to_tmp_allowed():
    assert _scan_bash_writes("cp data /tmp/backup") == []
    assert _scan_bash_writes("cp -r dir /tmp/dest") == []


def test_scan_tee_to_tmp_allowed():
    assert _scan_bash_writes("tee /tmp/log") == []


def test_scan_python_open_tmp_allowed():
    """Python 脚本写 /tmp 应放行。"""
    assert _scan_bash_writes("python3 -c \"open('/tmp/x', 'w').write('hi')\"") == []


def test_scan_no_write_no_violation():
    """纯读操作不报警，即使涉及外部路径。"""
    assert _scan_bash_writes("cat /etc/hosts") == []
    assert _scan_bash_writes("ls /var/log") == []


# ── _scan_bash_writes：拒绝 ─────────────────────────────────────────────────

def test_scan_redirect_to_etc_rejected():
    vs = _scan_bash_writes("echo x > /etc/passwd")
    assert len(vs) == 1
    assert "/etc/passwd" in vs[0]


def test_scan_cp_to_var_log_rejected():
    vs = _scan_bash_writes("cp data /var/log/x")
    assert len(vs) == 1


def test_scan_sed_inplace_external_rejected():
    vs = _scan_bash_writes("sed -i 's/a/b/' /etc/hosts")
    assert len(vs) == 1
    assert "/etc/hosts" in vs[0]


def test_scan_tee_external_rejected():
    vs = _scan_bash_writes("tee /etc/foo")
    assert len(vs) == 1


def test_scan_python_open_external_rejected():
    vs = _scan_bash_writes("python3 -c \"open('/etc/x', 'w').write('hi')\"")
    assert len(vs) == 1


# ── 混合场景 ─────────────────────────────────────────────────────────────────

def test_scan_mixed_tmp_ok_etc_rejected():
    """一行命令含 /tmp（OK）和 /etc（reject），只报 /etc。"""
    vs = _scan_bash_writes("cp /tmp/source /etc/dest")
    assert len(vs) == 1
    assert "/etc/dest" in vs[0]
