import os
import re
from pathlib import Path

IGNORE_DIRS = {
    '.git', 'node_modules', 'target', 'dist', 'build',
    '.mvn', '.claude', '__pycache__', 'logs', '.idea', '.vscode'
}
CODE_EXTS = {'.java', '.cs', '.ts', '.tsx', '.vue', '.js', '.sql', '.xml', '.csv'}

# Bỏ qua getter/setter boilerplate để tiết kiệm 60% dung lượng map
BOILERPLATE = re.compile(r'^\s*(public|private|protected)?\s*[\w<>\[\]]+\s+(get|set|is)[A-Z]\w*\s*\(')

PATTERNS = [
    # Java / Spring Boot
    re.compile(r'^\s*(public|private|protected)?\s*(abstract\s+|static\s+)*(class|interface|enum|record)\s+([a-zA-Z0-9_]+)'),
    re.compile(r'^\s*@(RestController|Controller|Service|Repository|RequestMapping|GetMapping|PostMapping|PutMapping|DeleteMapping|Transactional).*'),
    re.compile(r'^\s*(public|protected)\s+(?!class|interface|enum)[\w<>\[\],\s]+\s+([a-zA-Z0-9_]+)\s*\('),
    # Vue 3 / TypeScript / JS
    re.compile(r'^\s*(export\s+(default\s+)?)?(async\s+)?(function|const|class|interface|type)\s+([a-zA-Z0-9_]+)'),
    re.compile(r'^\s*(import\s+.*from\s+[\'"].*[\'"])'),
    # API calls & Endpoints
    re.compile(r'.*(axios|request|fetch|\$http)\.(get|post|put|delete|patch)\s*\([\'`]([^\'"`]+)[\'`]'),
    # SQL / MyBatis / JPA
    re.compile(r'^\s*CREATE\s+(OR\s+REPLACE\s+)?(PROCEDURE|FUNCTION|VIEW|TABLE)\s+([a-zA-Z0-9_.]+)', re.IGNORECASE),
    re.compile(r'^\s*<(select|insert|update|delete)\s+id="([^"]+)"'),
]


def scan_file(filepath, ext):
    sigs = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            in_style = False
            for i, line in enumerate(f, 1):
                stripped = line.strip()
                # Bỏ qua khối <style> trong file .vue để tiết kiệm token
                if ext == '.vue':
                    if stripped.startswith('<style'):
                        in_style = True
                        continue
                    if stripped.startswith('</style>'):
                        in_style = False
                        continue
                    if in_style:
                        continue

                if not stripped or len(line) > 180 or BOILERPLATE.match(line):
                    continue

                for p in PATTERNS:
                    if p.match(line):
                        sigs.append(f"  L{i}: {stripped[:110]}")
                        break
    except Exception:
        pass
    return sigs


def build_knowledge_base(root_dir="."):
    modules = {}
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        rel_root = os.path.relpath(root, root_dir)
        parts = rel_root.split(os.sep)
        # Nhóm theo 2 cấp thư mục đầu (vd: pfmis-frontend/src, pfmis-core/src)
        module_key = "/".join(parts[:2]) if len(parts) >= 2 else parts[0]

        for file in sorted(files):
            ext = Path(file).suffix.lower()
            if ext not in CODE_EXTS:
                continue
            if ext == '.xml' and not any(k in file.lower() for k in ['mapper', 'query', 'sql']):
                continue

            full_path = os.path.join(root, file)
            rel_path = (file if rel_root == "." else os.path.join(rel_root, file)).replace("\\", "/")

            if ext == '.csv':
                sigs = ["  [Data/Config CSV file]"]
            else:
                sigs = scan_file(full_path, ext)

            modules.setdefault(module_key, []).append((rel_path, sigs))

    os.makedirs(".claude/cache", exist_ok=True)

    # Tầng 1: Index cực nhẹ toàn bộ phân hệ
    with open(".claude/cache/01_index.md", "w", encoding="utf-8") as f:
        f.write("# PFMIS MODULE INDEX\n")
        for mod, items in sorted(modules.items()):
            f.write(f"\n## {mod} ({len(items)} files)\n")
            for path, _ in items:
                f.write(f"- `{path}`\n")

    # Tầng 2: Bản đồ chữ ký, API endpoints và imports
    with open(".claude/cache/02_graph.md", "w", encoding="utf-8") as f:
        f.write("# PFMIS DEPENDENCY & SIGNATURE GRAPH\n")
        for mod, items in sorted(modules.items()):
            f.write(f"\n## {mod}\n")
            for path, sigs in items:
                f.write(f"- `{path}`\n")
                for s in sigs[:30]:
                    f.write(f"{s}\n")

    print(f"Mapped {sum(len(v) for v in modules.values())} files -> .claude/cache/")


if __name__ == "__main__":
    build_knowledge_base()
