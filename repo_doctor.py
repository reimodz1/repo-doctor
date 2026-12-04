"""Read-only project configuration diagnostics."""
import argparse
import json
import tomllib
from pathlib import Path

def scan(root):
    findings = []
    def report(code, file, message):
        findings.append({"code": code, "file": file, "message": message})
    for name, parser in (("package.json", json.loads), ("pyproject.toml", tomllib.loads)):
        path = root / name
        if path.is_symlink():
            report("skipped", name, "Symbolic link skipped.")
            continue
        if not path.exists():
            continue
        try:
            if path.stat().st_size > 2_000_000:
                report("skipped", name, "Configuration exceeds size limit.")
                continue
            data = parser(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Expected an object")
        except (OSError, ValueError):
            report("invalid-config", name, "Check configuration syntax and file permissions.")
            continue
        if name == "package.json":
            for key in ("dependencies", "devDependencies", "scripts"):
                if key in data and not isinstance(data[key], dict):
                    report("invalid-field", name, f"{key} must be an object.")
            if not any((root / f).is_file() for f in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb")):
                report("no-lockfile", name, "Consider a lockfile for reproducible installs.")
    if not any(p.name.lower().startswith("readme") and p.is_file() for p in root.iterdir()):
        report("no-readme", "README", "Document installation and usage.")
    if not (root / ".gitignore").is_file():
        report("no-gitignore", ".gitignore", "Consider ignoring local build and environment files.")
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.path)
    if not root.is_dir():
        parser.error("Path must be a directory.")
    try:
        findings = scan(root)
    except OSError:
        parser.error("Unable to read project directory.")
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            print(f"{item['code']}: {item['file']}: {item['message']}")
        print(f"{len(findings)} finding(s).")
    return 1 if findings else 0

if __name__ == "__main__":
    raise SystemExit(main())
