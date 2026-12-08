"""Kiểm tài liệu sản phẩm: truy vết FR/NT/TC, từ đã bỏ, link và mã ADR, "chờ #N".

Luật ADR (docs/ trừ docs/adr/, và context/): ADR-NNNN phải có trong docs/adr/, và lần
nhắc đầu tiên của mỗi ADR trong một file phải là link tới đúng file ADR đó. Các lần nhắc
sau được ghi mã trơn.

Cách chạy (từ gốc repo):
    python scripts/check-docs.py           # kiểm hết, không gọi mạng
    python scripts/check-docs.py --gh      # thêm: "chờ #N" mà issue #N đã đóng (cần gh)

Tham số:
    --gh          gọi `gh issue view` để kiểm các chỗ "chờ #N".
    --root PATH   gốc repo cần kiểm (mặc định: thư mục cha của scripts/).
    -v            in cả cảnh báo: link trong docs/product/ tới file tài liệu chưa viết.

In mỗi lỗi một dòng `file:dòng: [luật] nội dung`; thoát mã 1 khi có lỗi.
Các luật dựa trên SRS mục 1.2, tests/khuon.md mục 2, 3, 8, mục "Đã bỏ" của
context/GLOSSARY.md và docs/agents/cum-da-bo.md.
"""

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

FR_DEF = re.compile(r"^\*\*(FR-[A-Z]+-\d+)\*\*(.*)")
NT_DEF = re.compile(r"^- \[[ xX]\] \*\*(NT-[A-Z]+-\d+)\*\*")
TC_DEF = re.compile(r"^#### (TC-[A-Z]+-\d+) ·(.*)")
CODE_REF = re.compile(r"\b((?:FR|NT|TC)-[A-Z]+-\d+)\b")
REQ_REF = re.compile(r"\b(FR-[A-Z]+-\d+|(?:CLD|WIN|PERF|A11Y|UPD|SAFE|PRIV|TEST|GC)-\d+)\b")
TC_RANGE = re.compile(r"\b(TC-[A-Z]+-)(\d+) đến TC-[A-Z]+-(\d+)\b")
TC_REF = re.compile(r"\b(TC-[A-Z]+-\d+)\b")
LINK = re.compile(r"\]\(([^)\s]+)\)")
ADR_REF = re.compile(r"\bADR-(\d{4})\b")
LINK_OR_CODE = re.compile(r"\[([^\]]*)\]\(([^)\s]*)\)|`[^`]*`")
PENDING = re.compile(r"chờ ((?:#\d+(?:,\s*|\s+và\s+)?)+)")
ALLOW_RETIRED = ("thay", "bỏ", "không còn", "không có", "trước", "ban đầu")
ALLOW_PHRASE = ALLOW_RETIRED + ("sau 1.0",)
PHRASE_DEF = re.compile(r"^- `(.+?)` → (.+)$")

errors = []
warnings = []


def err(path, line, rule, msg):
    errors.append(f"{path}:{line}: [{rule}] {msg}")


def read_lines(path):
    return path.read_text(encoding="utf-8").splitlines()


def rel(root, path):
    return path.relative_to(root).as_posix()


def parse_features(root, files):
    """Trả về fr {mã: (file, dòng, bỏ?)}, nt {mã: (file, dòng)}, fr_nt {fr: [nt]}."""
    fr, nt, fr_nt = {}, {}, defaultdict(list)
    for path in files:
        current = None
        for i, line in enumerate(read_lines(path), 1):
            m = FR_DEF.match(line)
            if m:
                code = m.group(1)
                if code in fr:
                    err(rel(root, path), i, "ma-trung", f"{code} đã định nghĩa ở dòng {fr[code][1]}")
                fr[code] = (rel(root, path), i, "(bỏ)" in m.group(2)[:10])
                current = code
                continue
            m = NT_DEF.match(line)
            if m:
                code = m.group(1)
                if code in nt:
                    err(rel(root, path), i, "ma-trung", f"{code} đã định nghĩa ở dòng {nt[code][1]}")
                nt[code] = (rel(root, path), i)
                continue
            if current and line.startswith("Truy về:"):
                fr_nt[current] += re.findall(r"NT-[A-Z]+-\d+", line)
            elif line.startswith("#"):
                current = None
    return fr, nt, fr_nt


def parse_tests(path):
    """Trả về tcs [(mã, dòng, bỏ?, reqs, dạng)] và bảng truy vết [(dòng, reqs, tcs)]."""
    tcs, table = [], []
    lines = read_lines(path)
    in_table = False
    for i, line in enumerate(lines, 1):
        m = TC_DEF.match(line)
        if m:
            tcs.append({"code": m.group(1), "line": i, "dropped": "(bỏ)" in m.group(2),
                        "reqs": [], "dang": ""})
            continue
        if re.match(r"^## .*[Tt]ruy vết", line):
            in_table = True
            continue
        if line.startswith("## "):
            in_table = False
        if in_table and line.startswith("|") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 2:
                right = TC_RANGE.sub(
                    lambda r: ", ".join(f"{r.group(1)}{n:0{len(r.group(2))}d}"
                                        for n in range(int(r.group(2)), int(r.group(3)) + 1)),
                    cells[1])
                reqs = REQ_REF.findall(cells[0])
                if reqs:
                    table.append((i, reqs, TC_REF.findall(right)))
            continue
        if tcs and line.startswith("| Truy về |"):
            tcs[-1]["reqs"] = REQ_REF.findall(line)
            tcs[-1]["pending"] = "chờ #" in line
        elif tcs and line.startswith("| Dạng |"):
            tcs[-1]["dang"] = line
    return tcs, table


def check_traceability(root):
    prod = root / "docs/product"
    feature_files = sorted((prod / "features").glob("*.md"))
    test_files = [p for p in sorted((prod / "tests").glob("*.md")) if p.name != "khuon.md"]
    fr, nt, fr_nt = parse_features(root, feature_files)

    # FR truy về NT có thật; NT nào cũng có FR.
    covered_nt = set()
    for code, (path, line, dropped) in fr.items():
        if dropped:
            continue
        if not fr_nt.get(code):
            err(path, line, "fr-nt", f"{code} thiếu dòng \"Truy về: NT-…\"")
        for n in fr_nt.get(code, []):
            covered_nt.add(n)
            if n not in nt:
                err(path, line, "fr-nt", f"{code} truy về {n}, không có NT này")
    for code, (path, line) in nt.items():
        if code not in covered_nt:
            err(path, line, "nt-phu", f"{code} không có FR nào truy về")

    tc_all = {}
    fr_tests = defaultdict(list)  # fr -> [(tc, chính?)]
    for path in test_files:
        rp = rel(root, path)
        tcs, table = parse_tests(path)
        # Mã TC duy nhất, tăng dần theo thứ tự xuất hiện.
        prev = 0
        for t in tcs:
            n = int(t["code"].rsplit("-", 1)[1])
            if t["code"] in tc_all:
                err(rp, t["line"], "ma-trung", f"{t['code']} đã định nghĩa ở {tc_all[t['code']]}")
            elif n != prev + 1:
                err(rp, t["line"], "ma-tc", f"{t['code']} không liền sau mã trước (mong đợi số {prev + 1})")
            tc_all[t["code"]] = f"{rp}:{t['line']}"
            prev = n
            if not t["dropped"] and not t["reqs"] and not t.get("pending"):
                err(rp, t["line"], "truy-ve", f"{t['code']} không truy về FR hay yêu cầu nào")
            for r in t["reqs"]:
                if r.startswith("FR-"):
                    fr_tests[r].append((t["code"], "Chính" in t["dang"]))

        # Bảng truy vết khớp "Truy về", theo cả hai chiều, với TC của chính file này.
        own = {t["code"]: t for t in tcs}
        row_of = defaultdict(set)
        for line, reqs, row_tcs in table:
            for r in reqs:
                row_of[r].update(row_tcs)
            for tc in row_tcs:
                if tc in own and not set(reqs) & set(own[tc]["reqs"]):
                    err(rp, line, "bang-truy-vet",
                        f"bảng ghi {tc} cho {', '.join(reqs)}, nhưng \"Truy về\" của {tc} không có")
        # Bảng của xuyen-nhom.md và chung.md chỉ ghi yêu cầu chung, không ghi FR.
        table_has_fr = any(r.startswith("FR-") for _, reqs, _ in table for r in reqs)
        if table:
            for t in tcs:
                for r in t["reqs"]:
                    if r.startswith("FR-") and not table_has_fr:
                        continue
                    if t["code"] not in row_of.get(r, set()):
                        err(rp, t["line"], "bang-truy-vet",
                            f"{t['code']} truy về {r}, nhưng bảng truy vết không ghi {t['code']} ở dòng {r}")

    # FR nào cũng có test; FR Bắt buộc có test Dạng Chính (khuôn mục 8).
    for code, (path, line, dropped) in fr.items():
        if dropped:
            continue
        tests = fr_tests.get(code, [])
        if not tests:
            err(path, line, "fr-test", f"{code} chưa có test case nào")
        elif not any(chinh for _, chinh in tests):
            err(path, line, "fr-test", f"{code} chưa có test case Dạng Chính")

    # Mã FR, NT, TC được nhắc tới phải có thật.
    defined = set(fr) | set(nt) | set(tc_all)
    groups = {c.split("-")[1] for c in fr}
    for path in [prod / "PRD.md", prod / "SRS.md", *feature_files, *test_files]:
        for i, line in enumerate(read_lines(path), 1):
            for code in CODE_REF.findall(line):
                if code.split("-")[1] in groups | {"XN", "SRS"} and code not in defined:
                    err(rel(root, path), i, "ma-khong-co", f"{code} không được định nghĩa ở đâu")


def retired_terms(root):
    terms, inside = [], False
    path = root / "context/GLOSSARY.md"
    for line in read_lines(path):
        if line.startswith("## "):
            inside = line.strip() == "## Đã bỏ"
        elif inside:
            m = re.match(r"^\*\*(.+?)\*\*:", line)
            if m:
                terms.append(m.group(1))
    return terms


def check_retired(root):
    terms = retired_terms(root)
    files = sorted((root / "docs/product").rglob("*.md")) + sorted((root / "context").rglob("*.md"))
    for path in files:
        inside = False
        for i, line in enumerate(read_lines(path), 1):
            if path.name == "GLOSSARY.md" and line.startswith("## "):
                inside = line.strip() == "## Đã bỏ"
            if inside or line.startswith("_Avoid_:"):
                continue
            low = line.lower()
            for term in terms:
                t = term.lower()
                starts = [m.start() for m in re.finditer(re.escape(t), low)]
                # Hợp lệ khi ngay trước từ đã bỏ (trong 40 ký tự) có một chữ trong ALLOW_RETIRED.
                bad = [st for st in starts if not any(w in low[max(0, st - 40):st] for w in ALLOW_RETIRED)]
                if bad:
                        err(rel(root, path), i, "tu-da-bo",
                            f"\"{term}\" đã bỏ (GLOSSARY mục Đã bỏ); sửa theo quy tắc mới, "
                            "hoặc nói rõ là đã thay/bỏ")


def retired_phrases(root):
    phrases = []
    for line in read_lines(root / "docs/agents/cum-da-bo.md"):
        m = PHRASE_DEF.match(line)
        if m:
            phrases.append((re.compile(m.group(1), re.IGNORECASE), m.group(2)))
    return phrases


def check_phrases(root):
    # Cách viết cũ của hành vi đã đổi; hợp lệ khi trong 40 ký tự trước hay sau có chữ ở ALLOW_PHRASE.
    phrases = retired_phrases(root)
    files = sorted((root / "docs/product").rglob("*.md")) + sorted((root / "context").rglob("*.md"))
    for path in files:
        for i, line in enumerate(read_lines(path), 1):
            low = line.lower()
            for pattern, new in phrases:
                for m in pattern.finditer(line):
                    near = low[max(0, m.start() - 40):m.start()] + " " + low[m.end():m.end() + 40]
                    if not any(w in near for w in ALLOW_PHRASE):
                        err(rel(root, path), i, "cum-da-bo",
                            f"\"{m.group(0)}\" là cách viết cũ; nay: {new} (docs/agents/cum-da-bo.md)")


def check_links(root):
    tracked = subprocess.run(["git", "ls-files", "*.md"], cwd=root, capture_output=True,
                             text=True, encoding="utf-8", check=True).stdout.split("\n")
    adr_nums = {p.name[:4] for p in (root / "docs/adr").glob("[0-9][0-9][0-9][0-9]-*.md")}
    for name in filter(None, tracked):
        path = root / name
        if not path.exists():
            continue
        fence = False
        adr_seen = set()  # ADR đã nhắc trong file này
        check_adr_link = name.startswith(("docs/", "context/")) and not name.startswith("docs/adr/")
        for i, line in enumerate(read_lines(path), 1):
            if line.lstrip().startswith("```"):
                fence = not fence
            if fence:
                continue
            for target in LINK.findall(line):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                file_part = target.split("#", 1)[0]
                target_path = (path.parent / file_part).resolve()
                if not target_path.exists():
                    msg = f"{name}:{i}: [link] link tới {target} không có file"
                    if target_path.is_relative_to(root / "docs/product"):
                        warnings.append(msg + " (file tài liệu chưa viết?)")
                    else:
                        errors.append(msg)
            if name.startswith(("docs/", "context/")) and not name.startswith("docs/adr/0000"):
                for num in ADR_REF.findall(line):
                    if num not in adr_nums:
                        err(name, i, "adr", f"ADR-{num} không có trong docs/adr/")
            if check_adr_link:
                check_adr_first_link(name, i, line, adr_seen, adr_nums)


def check_adr_first_link(name, i, line, seen, adr_nums):
    """Lần nhắc đầu tiên của ADR-NNNN trong file phải là link tới docs/adr/NNNN-*.md."""
    spans = [(m.start(), m.end(), m.group(1), m.group(2)) for m in LINK_OR_CODE.finditer(line)]
    for m in ADR_REF.finditer(line):
        num = m.group(1)
        if num in seen or num not in adr_nums:
            continue
        seen.add(num)
        span = next((s for s in spans if s[0] <= m.start() < s[1]), None)
        if span and span[3] is not None and re.search(rf"(^|/)adr/{num}-[^/]*\.md(#|$)", span[3]):
            continue
        if span and span[3] is None:  # trong `code`: không bắt buộc link
            continue
        err(name, i, "adr-link",
            f"lần nhắc đầu tiên của ADR-{num} trong file phải là link tới docs/adr/{num}-….md")


def check_pending(root):
    refs = defaultdict(list)
    for path in sorted((root / "docs/product").rglob("*.md")):
        if path.name == "khuon.md":
            continue
        for i, line in enumerate(read_lines(path), 1):
            for group in PENDING.findall(line):
                for num in re.findall(r"#(\d+)", group):
                    refs[num].append((rel(root, path), i))
    for num, places in refs.items():
        out = subprocess.run(["gh", "issue", "view", num, "--json", "state"], cwd=root,
                             capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            err(*places[0], "cho-issue", f"không đọc được issue #{num}: {out.stderr.strip()}")
            continue
        if json.loads(out.stdout)["state"] == "CLOSED":
            for path, line in places:
                err(path, line, "cho-issue", f"còn \"chờ #{num}\" nhưng #{num} đã đóng; thay bằng mã FR thật")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--gh", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    check_traceability(root)
    check_retired(root)
    check_phrases(root)
    check_links(root)
    if args.gh:
        check_pending(root)
    for w in warnings if args.verbose else []:
        print("cảnh báo:", w)
    for e in errors:
        print(e)
    note = f" ({len(warnings)} link tới file tài liệu chưa viết; -v để xem)" if warnings else ""
    print((f"check-docs: {len(errors)} lỗi" if errors else "check-docs: ổn") + note)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
