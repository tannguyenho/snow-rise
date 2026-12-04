#!/usr/bin/env python3
"""Chuẩn hoá ID và nối link trong đồ thị graphify.

Agent đọc tài liệu đặt ID theo file nó đang đọc, nên một ADR hay một file được trích ở
chỗ khác thường thành node bản sao (vd. changelog_adr_0017), hoặc cạnh trỏ tới ID không
tồn tại (vd. docs_adr_0017_<slug> thay vì ..._adr). Script này:

1. Đổi đầu cạnh đang trỏ vào ID không tồn tại sang node có thật: X -> X_doc, X_adr.
2. Thêm cạnh `references` (EXTRACTED) từ node bản sao về node gốc:
   - node có mã ADR-NNNN trong ID -> node của file docs/adr/NNNN-*.md;
   - node tài liệu có đường dẫn .md trong nhãn -> node của file đó (chỉ khi khớp đúng một file).
3. Mỗi link markdown từ file A tới file B trong repo thành cạnh `references` (EXTRACTED)
   từ node của A tới node của B, kèm số dòng. Không cần agent đọc lại.

Node của một file: ID là <stem>_doc, <stem>_adr hoặc <stem>, với stem là đường dẫn
tương đối bỏ đuôi, mọi ký tự không phải chữ/số thành "_" (vd. docs/product/SRS.md ->
docs_product_srs_doc; docs/adr/0017-bo-moc.md -> docs_adr_0017_bo_moc_adr).

Cách chạy:
    python scripts/graphify-normalize.py graphify-out           # sửa các .graphify_chunk_*.json
    python scripts/graphify-normalize.py graphify-out --graph   # áp bước 3 thẳng vào graph.json

Chế độ chunk: `/graphify --update` gọi sau bước kiểm coverage, trước khi gộp chunk; chỉ
xử lý file của lượt này. Chế độ --graph: chạy một lần sau một bản dựng cũ chưa có bước 3;
nhớ chạy `graphify export html` sau đó để graph.html khớp.
"""
import glob
import json
import re
import sys
from pathlib import Path, PurePosixPath

LINK = re.compile(r"\]\(([^)\s]+)\)")


def rel(path: str, root: Path) -> str:
    """Đường dẫn tương đối kiểu posix so với gốc repo."""
    p = Path(path)
    if p.is_absolute():
        try:
            return p.resolve().relative_to(root.resolve()).as_posix()
        except (ValueError, OSError):
            return PurePosixPath(*p.parts).as_posix()
    return PurePosixPath(path.replace('\\', '/')).as_posix()


def stem_id(relpath: str) -> str:
    s = str(PurePosixPath(relpath).with_suffix('')).casefold()
    return re.sub(r'_+', '_', re.sub(r'[^\w]', '_', s)).strip('_')


def file_nodes(nodes: dict, root: Path) -> tuple[dict, list]:
    """Trả {file: ID node của file} và danh sách mọi file có trong đồ thị."""
    files = sorted({rel(n['source_file'], root) for n in nodes.values() if n.get('source_file')})
    out = {}
    for f in files:
        s = stem_id(f)
        for cand in (f'{s}_doc', f'{s}_adr', s):
            if cand in nodes:
                out[f] = cand
                break
    return out, files


def link_edges(files, file_node: dict, root: Path, source_file_of) -> list:
    """Cạnh references cho mỗi link markdown giữa hai file đều có node."""
    edges, seen = [], set()
    for f in files:
        src = file_node.get(f)
        path = root / f
        if not src or path.suffix.lower() != '.md' or not path.exists():
            continue
        fence = False
        for i, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if line.lstrip().startswith('```'):
                fence = not fence
            if fence:
                continue
            for target in LINK.findall(line):
                if re.match(r'^[a-z]+:', target) or target.startswith('#'):
                    continue
                t = (path.parent / target.split('#', 1)[0]).resolve()
                try:
                    tr = t.relative_to(root.resolve()).as_posix()
                except ValueError:
                    continue
                dst = file_node.get(tr)
                if not dst or dst == src or (src, dst) in seen:
                    continue
                seen.add((src, dst))
                edges.append({
                    'source': src, 'target': dst, 'relation': 'references',
                    'confidence': 'EXTRACTED', 'confidence_score': 1.0,
                    'source_file': source_file_of(f), 'source_location': f'L{i}', 'weight': 1.0,
                })
    return edges


def load_root(out: Path) -> Path:
    root_file = out / '.graphify_root'
    return Path(root_file.read_text(encoding='utf-8-sig').strip()) if root_file.exists() else Path('.')


def normalize_graph(out: Path) -> int:
    root = load_root(out)
    gp = out / 'graph.json'
    g = json.loads(gp.read_text(encoding='utf-8'))
    key = 'links' if 'links' in g else 'edges'
    nodes = {n['id']: n for n in g['nodes']}
    file_node, files = file_nodes(nodes, root)
    have = {(e['source'], e['target']) for e in g[key]} | {(e['target'], e['source']) for e in g[key]}
    new = [e for e in link_edges(files, file_node, root, lambda f: f) if (e['source'], e['target']) not in have]
    for e in new:
        e['_origin'] = 'semantic'
    g[key].extend(new)
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'graphify-normalize --graph: thêm {len(new)} cạnh từ link markdown vào graph.json')
    return 0


def normalize_chunks(out: Path) -> int:
    root = load_root(out)
    chunk_paths = sorted(glob.glob(str(out / '.graphify_chunk_*.json')))
    if not chunk_paths:
        print('graphify-normalize: không có chunk nào, bỏ qua')
        return 0
    chunks = {p: json.loads(Path(p).read_text(encoding='utf-8')) for p in chunk_paths}

    # Mọi node đã biết: đồ thị hiện có + AST của lượt này + các chunk.
    nodes = {}
    for name in ('graph.json', '.graphify_ast.json'):
        p = out / name
        if p.exists():
            for n in json.loads(p.read_text(encoding='utf-8')).get('nodes', []):
                nodes[n['id']] = n
    for d in chunks.values():
        for n in d.get('nodes', []):
            nodes[n['id']] = n
    file_node, known_files = file_nodes(nodes, root)
    adr_node = {}
    for f, i in file_node.items():
        m = re.match(r'docs/adr/(\d{4})-', f)
        if m:
            adr_node[m.group(1)] = i

    # 1) Đổi đầu cạnh trỏ vào ID không tồn tại.
    def fix(x: str) -> str:
        if x in nodes:
            return x
        for cand in (f'{x}_doc', f'{x}_adr'):
            if cand in nodes:
                return cand
        return x

    remapped = 0
    for d in chunks.values():
        for e in d.get('edges', []):
            for k in ('source', 'target'):
                nx = fix(e[k])
                if nx != e[k]:
                    e[k], remapped = nx, remapped + 1
        for h in d.get('hyperedges', []):
            new = [fix(x) for x in h.get('nodes', [])]
            remapped += sum(a != b for a, b in zip(new, h.get('nodes', [])))
            h['nodes'] = new

    # 2) Nối bản sao về node gốc (chỉ node của lượt này, tức trong chunk).
    existing = {(e['source'], e['target']) for d in chunks.values() for e in d.get('edges', [])}
    bridged = 0
    for d in chunks.values():
        for n in d.get('nodes', []):
            i = n['id']
            target = None
            if not i.startswith('docs_adr_'):
                m = re.search(r'adr_?(\d{4})(?:_|$)', i)
                if m:
                    target = adr_node.get(m.group(1))
            if target is None and n.get('file_type') == 'document':
                for path in re.findall(r'([\w.\-/<>]+\.md)\b', n.get('label', '')):
                    hits = [f for f in known_files if f == path or f.endswith('/' + path)]
                    if len(hits) == 1 and hits[0] in file_node:
                        target = file_node[hits[0]]
                        break
            if not target or target == i or (i, target) in existing:
                continue
            d.setdefault('edges', []).append({
                'source': i, 'target': target, 'relation': 'references',
                'confidence': 'EXTRACTED', 'confidence_score': 1.0,
                'source_file': n.get('source_file'), 'source_location': None, 'weight': 1.0,
            })
            existing.add((i, target))
            bridged += 1

    # 3) Link markdown của các file trong lượt này thành cạnh.
    linked = 0
    for d in chunks.values():
        abs_of = {rel(n['source_file'], root): n['source_file'] for n in d.get('nodes', []) if n.get('source_file')}
        for e in link_edges(sorted(abs_of), file_node, root, lambda f: abs_of[f]):
            if (e['source'], e['target']) not in existing:
                d.setdefault('edges', []).append(e)
                existing.add((e['source'], e['target']))
                linked += 1

    for p, d in chunks.items():
        Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')

    left = sorted({e[k] for d in chunks.values() for e in d.get('edges', [])
                   for k in ('source', 'target') if e[k] not in nodes})
    print(f'graphify-normalize: đổi {remapped} đầu cạnh, nối {bridged} bản sao, thêm {linked} cạnh từ link markdown')
    if left:
        print('graphify-normalize: còn trỏ vào ID không tồn tại:', ', '.join(left))
    return 0


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = Path(args[0] if args else 'graphify-out')
    return normalize_graph(out) if '--graph' in sys.argv else normalize_chunks(out)


if __name__ == '__main__':
    sys.exit(main())
