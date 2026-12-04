#!/usr/bin/env python3
"""Tự cập nhật đồ thị graphify (graphify-out/) khi có PR vừa merge vào main.

Git hook post-merge và post-rewrite gọi script này sau khi pull main. Chỉ chạy khi các commit
mới kéo về có ít nhất một PR đã merge (commit "Merge pull request #N" hoặc squash "... (#N)"
trên nhánh chính); pull không mang PR nào thì bỏ qua. Script so sánh ORIG_HEAD với HEAD:
- có tài liệu đổi (.md, .txt, .pdf, ảnh…): chạy nền `claude -p "/graphify --update"`,
  agent đọc lại đúng các file đã đổi (tốn token, có trần chi phí);
- chỉ code đổi: chạy nền `graphify update .` (đọc AST, không tốn token);
- không đổi gì ngoài graphify-out/: không làm gì.
Hook trả về ngay; việc cập nhật chạy nền, ghi log vào graphify-out/sync.log.

Cách chạy:
    python scripts/graphify-sync.py launch <rev-gốc>   # hook gọi; tự tách ra chạy nền
    python scripts/graphify-sync.py run <rev-gốc>      # chạy ngay, chờ xong (để thử tay)
<rev-gốc> là commit trước khi pull, hook truyền ORIG_HEAD.

Biến môi trường:
    GRAPHIFY_SKIP_HOOK=1          bỏ qua lần này
    GRAPHIFY_SYNC_BRANCH          nhánh được tự cập nhật (mặc định main)
    GRAPHIFY_SYNC_BUDGET_USD      trần chi phí mỗi lần chạy claude (mặc định 10)
    GRAPHIFY_SYNC_NO_LLM=1        không gọi claude: chỉ cập nhật code, đánh dấu tài liệu cần cập nhật
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

OUT = Path('graphify-out')
LOG = OUT / 'sync.log'
LOCK = OUT / '.sync.lock'
PENDING = OUT / '.sync.pending'
NEEDS_UPDATE = OUT / '.needs_update'
LOCK_STALE_S = 3 * 3600
CLAUDE_TIMEOUT_S = 2 * 3600

DOC_SUFFIXES = {'.md', '.mdx', '.txt', '.rst', '.pdf', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'}

PROMPT = """/graphify --update

Bối cảnh: lượt này chạy tự động, không giao diện, từ git hook sau khi PR được merge vào main. Không có ai trả lời.
- Không hỏi lại, không dừng chờ xác nhận. Gặp cảnh báo kích thước corpus thì vẫn chạy trên toàn repo.
- Không commit, không push, không sửa file nào ngoài graphify-out/.
- Dặn thêm mỗi agent con đọc tài liệu: node đại diện cho một file có ID <stem>_doc (file trong docs/adr/ thì <stem>_adr), với stem là đường dẫn tương đối bỏ đuôi, ký tự không phải chữ/số thành "_" (vd. docs/product/SRS.md -> docs_product_srs_doc). Khi file đang đọc nhắc tới file khác hay một ADR, trỏ cạnh thẳng tới ID đó, không tạo node bản sao.
- Sau bước kiểm coverage (Step B3.5) và trước khi gộp chunk, chạy: python scripts/graphify-normalize.py graphify-out
- Đặt tên community bằng tiếng Việt, ngắn gọn.
- Cuối cùng in một dòng tóm tắt: số file đã cập nhật, số node, số cạnh, cảnh báo nếu có.
"""


def log(msg: str) -> None:
    OUT.mkdir(exist_ok=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(f'[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}\n')


def git(*args: str) -> str:
    r = subprocess.run(['git', '-c', 'core.quotePath=false', *args],
                       capture_output=True, text=True, encoding='utf-8')
    return r.stdout.strip() if r.returncode == 0 else ''


def changed_files(base: str) -> list[str]:
    if not base or not git('rev-parse', '--verify', '--quiet', f'{base}^{{commit}}'):
        return []
    files = git('diff', '--name-only', base, 'HEAD').splitlines()
    return [f for f in files if f and not f.startswith(f'{OUT.as_posix()}/')]


MERGED_PR = re.compile(r'^Merge pull request #\d+|\(#\d+\)$')


def merged_prs(base: str) -> list[str]:
    """Commit trên nhánh chính (first-parent) từ base tới HEAD là một PR đã merge."""
    if not base:
        return []
    subjects = git('log', '--first-parent', '--format=%s', f'{base}..HEAD').splitlines()
    return [s for s in subjects if MERGED_PR.search(s.strip())]


def should_run() -> str | None:
    """Trả lý do bỏ qua, hoặc None nếu được chạy."""
    if os.environ.get('GRAPHIFY_SKIP_HOOK') == '1':
        return 'GRAPHIFY_SKIP_HOOK=1'
    if not (OUT / 'graph.json').exists():
        return 'chưa có graphify-out/graph.json'
    git_dir = Path(git('rev-parse', '--absolute-git-dir') or '.')
    common = git('rev-parse', '--git-common-dir')
    if common and git_dir.resolve() != Path(common).resolve():
        return 'đang ở worktree phụ'
    branch = git('symbolic-ref', '--short', '-q', 'HEAD')
    want = os.environ.get('GRAPHIFY_SYNC_BRANCH', 'main')
    if branch != want:
        return f'nhánh {branch or "(detached)"} không phải {want}'
    return None


def python_exe() -> str:
    pinned = OUT / '.graphify_python'
    if pinned.exists():
        p = pinned.read_text(encoding='utf-8-sig').strip()
        if p and Path(p).exists():
            return p
    return sys.executable


def launch(base: str) -> int:
    """Hook gọi: kiểm nhanh rồi tách tiến trình chạy nền, trả về ngay."""
    reason = should_run()
    if reason:
        return 0
    # Chốt rev thành mã commit ngay: tiến trình nền chạy sau, lúc đó ORIG_HEAD có thể đã đổi.
    base = git('rev-parse', '--verify', '--quiet', f'{base}^{{commit}}') or base
    if not merged_prs(base):
        return 0
    files = changed_files(base)
    if not files:
        return 0
    kw = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
              cwd=os.getcwd(), close_fds=True)
    cmd = [python_exe(), str(Path(__file__).resolve()), 'run', base]
    if os.name == 'nt':
        flags = 0x08000000 | 0x00000200  # CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP
        try:
            subprocess.Popen(cmd, creationflags=flags | 0x01000000, **kw)  # + CREATE_BREAKAWAY_FROM_JOB
        except OSError:
            subprocess.Popen(cmd, creationflags=flags, **kw)
    else:
        subprocess.Popen(cmd, start_new_session=True, **kw)
    print(f'[graphify-sync] PR vừa merge, {len(files)} file đổi trên main - đang cập nhật đồ thị ở nền (log: {LOG.as_posix()})')
    return 0


def take_lock() -> bool:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        if time.time() - LOCK.stat().st_mtime > LOCK_STALE_S:
            LOCK.unlink(missing_ok=True)
            return take_lock()
        return False
    with os.fdopen(fd, 'w') as f:
        f.write(f'{os.getpid()} {datetime.now().isoformat()}\n')
    return True


def run_claude() -> bool:
    if os.environ.get('GRAPHIFY_SYNC_NO_LLM') == '1':
        log('GRAPHIFY_SYNC_NO_LLM=1: không gọi claude, đánh dấu tài liệu cần cập nhật')
        NEEDS_UPDATE.touch()
        return False
    exe = shutil.which('claude')
    if not exe:
        log('không tìm thấy lệnh claude trên PATH; đánh dấu cần cập nhật')
        NEEDS_UPDATE.touch()
        return False
    budget = os.environ.get('GRAPHIFY_SYNC_BUDGET_USD', '10')
    cmd = [exe, '-p', '--max-budget-usd', budget, '--output-format', 'json',
           '--allowedTools', 'Bash', 'PowerShell', 'Read', 'Write', 'Edit', 'Glob', 'Grep', 'Agent', 'Skill']
    env = dict(os.environ, GRAPHIFY_SKIP_HOOK='1')
    log(f'chạy claude -p "/graphify --update" (trần ${budget})')
    try:
        r = subprocess.run(cmd, input=PROMPT, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=CLAUDE_TIMEOUT_S, env=env)
    except subprocess.TimeoutExpired:
        log(f'claude chạy quá {CLAUDE_TIMEOUT_S // 60} phút, dừng; đánh dấu cần cập nhật')
        NEEDS_UPDATE.touch()
        return False
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        d = {}
    cost = d.get('total_cost_usd')
    result = (d.get('result') or r.stdout or r.stderr or '').strip()
    log(f'claude xong: rc={r.returncode}, chi phí=${cost if cost is not None else "?"}, '
        f'lỗi={d.get("is_error")}\n    {result[-1500:]}')
    ok = r.returncode == 0 and not d.get('is_error')
    if ok:
        NEEDS_UPDATE.unlink(missing_ok=True)
    else:
        NEEDS_UPDATE.touch()
    return ok


def run_code_update() -> bool:
    log('chỉ code đổi: chạy graphify update . (không tốn token)')
    r = subprocess.run([python_exe(), '-m', 'graphify', 'update', '.'], capture_output=True,
                       text=True, encoding='utf-8', errors='replace',
                       env=dict(os.environ, GRAPHIFY_SKIP_HOOK='1'))
    log(f'graphify update xong: rc={r.returncode}\n    {(r.stdout + r.stderr).strip()[-800:]}')
    return r.returncode == 0


def run(base: str) -> int:
    reason = should_run()
    if reason:
        log(f'bỏ qua: {reason}')
        return 0
    if not take_lock():
        PENDING.write_text(base, encoding='utf-8')
        log(f'đang có lượt cập nhật khác; hẹn chạy lại với gốc {base[:10]}')
        return 0
    try:
        while True:
            files = changed_files(base)
            docs = [f for f in files if Path(f).suffix.lower() in DOC_SUFFIXES]
            log(f'gốc {base[:10]}: {len(files)} file đổi ({len(docs)} tài liệu)')
            if docs:
                run_claude()
            elif files:
                run_code_update()
            if not PENDING.exists():
                break
            base = PENDING.read_text(encoding='utf-8').strip()
            PENDING.unlink(missing_ok=True)
    finally:
        LOCK.unlink(missing_ok=True)
    return 0


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in ('launch', 'run'):
        print(__doc__)
        return 2
    os.chdir(git('rev-parse', '--show-toplevel') or '.')
    return launch(sys.argv[2]) if sys.argv[1] == 'launch' else run(sys.argv[2])


if __name__ == '__main__':
    sys.exit(main())
