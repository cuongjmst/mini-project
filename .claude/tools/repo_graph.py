import os
import re
from pathlib import Path

IGNORE_DIRS = {
    '.git', 'node_modules', 'dist', 'build', '.claude',
    '.agents', '.vitest-cache', '__pycache__', '.idea', '.vscode'
}
IGNORE_FILES = {'package-lock.json'}
CODE_EXTS = {'.js', '.ts', '.jsx', '.tsx', '.css', '.html', '.yml', '.yaml'}

JS_PATTERNS = [
    re.compile(r'^\s*import\s+.*'),
    re.compile(r'^\s*(export\s+(default\s+)?)?(async\s+)?(function|class)\s+([a-zA-Z0-9_]+)'),
    re.compile(r'^\s*(export\s+)?const\s+([a-zA-Z0-9_]+)\s*=\s*(async\s*)?(\(|document\.|getEl\()'),
    re.compile(r'.*\b(fetch|getElementById|querySelector|querySelectorAll|getEl|addEventListener)\s*\('),
]

HTML_PATTERN = re.compile(r'.*(<title>|id=["\'][^"\']+["\']|<script\s+[^>]*src=)')
CSS_SELECTOR = re.compile(r'^\s*([.#a-zA-Z*][^{};]*)\{\s*$')


def scan_file(filepath, ext):
    sigs = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            for i, line in enumerate(f, 1):
                stripped = line.strip()
                if not stripped or len(line) > 160:
                    continue

                if ext in {'.js', '.ts', '.jsx', '.tsx'}:
                    if any(p.match(line) for p in JS_PATTERNS):
                        sigs.append(f"  L{i}: {stripped[:110]}")
                elif ext == '.html':
                    if HTML_PATTERN.match(line):
                        sigs.append(f"  L{i}: {stripped[:110]}")
                elif ext == '.css':
                    m = CSS_SELECTOR.match(line)
                    if m:
                        sigs.append(f"  L{i}: {m.group(1).strip()} {{ ... }}")
                elif ext in {'.yml', '.yaml'}:
                    if stripped.startswith(('name:', 'on:', 'jobs:', '- name:', 'run:')):
                        sigs.append(f"  L{i}: {stripped[:110]}")
    except Exception:
        pass
    return sigs


def build_knowledge_base(root_dir="."):
    modules = {}
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        rel_root = os.path.relpath(root, root_dir)
        module_key = rel_root.split(os.sep)[0] if rel_root != "." else "root"

        for file in sorted(files):
            if file in IGNORE_FILES:
                continue
            ext = Path(file).suffix.lower()
            if ext not in CODE_EXTS:
                continue

            full_path = os.path.join(root, file)
            rel_path = (file if rel_root == "." else os.path.join(rel_root, file)).replace("\\", "/")
            sigs = scan_file(full_path, ext)
            modules.setdefault(module_key, []).append((rel_path, sigs))

    os.makedirs(".claude/cache", exist_ok=True)

    with open(".claude/cache/01_index.md", "w", encoding="utf-8") as f:
        f.write("# MINI-PROJECT FILE INDEX\n")
        for mod, items in sorted(modules.items()):
            f.write(f"\n## {mod} ({len(items)} files)\n")
            for path, _ in items:
                f.write(f"- `{path}`\n")

    with open(".claude/cache/02_graph.md", "w", encoding="utf-8") as f:
        f.write("# MINI-PROJECT DEPENDENCY & SIGNATURE GRAPH\n")
        for mod, items in sorted(modules.items()):
            f.write(f"\n## {mod}\n")
            for path, sigs in items:
                f.write(f"- `{path}`\n")
                for s in sigs[:30]:
                    f.write(f"{s}\n")

    print(f"Mapped {sum(len(v) for v in modules.values())} files -> .claude/cache/")


if __name__ == "__main__":
    build_knowledge_base()
