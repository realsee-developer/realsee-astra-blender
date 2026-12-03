"""Check public files, including the explicitly published source-data manifest."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def verify_file(path: Path, entry: dict) -> None:
    if path.stat().st_size != entry["bytes"]:
        raise ValueError(f"{path.name}: size differs from the published manifest")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != entry["sha256"]:
        raise ValueError(f"{path.name}: SHA-256 differs from the published manifest")


def check_manifest(directory: Path, entries: list, key: str, base: Path) -> None:
    checksums = {}
    for entry in entries:
        name = entry[key]
        path = base / name
        if not path.resolve().is_relative_to(directory.resolve()) or name in checksums:
            raise ValueError(f"{directory.name}: invalid or duplicate manifest path {name}")
        checksums[name] = entry["sha256"]
        if path.exists():
            verify_file(path, entry)
    lines = (directory / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if sorted(lines) != sorted(f"{digest}  {name}" for name, digest in checksums.items()):
        raise ValueError(f"{directory.name}: SHA256SUMS differs from the manifest")


def main() -> None:
    result = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT)
    names = sorted(set(result.decode().split("\0")) - {""})
    public = set(names)
    manifest = json.loads((ROOT / "data/manifest.json").read_text(encoding="utf-8"))
    artifacts = ROOT / "artifacts"
    assets = json.loads((artifacts / "manifest.json").read_text(encoding="utf-8"))["assets"]
    check_manifest(ROOT / "data", manifest["files"], "path", ROOT)
    check_manifest(artifacts, assets, "file", artifacts)
    metadata = {"data/README.md", "data/README.zh-CN.md", "data/manifest.json", "data/SHA256SUMS",
                "artifacts/manifest.json", "artifacts/SHA256SUMS", "artifacts/NOTICE.txt"}
    problems = []
    total = 0
    personal_path = re.compile(r"/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\[^\\\s]+\\")
    secret = re.compile(r"AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|"
                        r"sk-[A-Za-z0-9]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")
    for name in names:
        path = ROOT / name
        if name.split("/")[0] in {"output", "research"}:
            problems.append(f"{name}: private/generated directory included")
        if name.startswith(("data/", "artifacts/")) and name not in metadata:
            problems.append(f"{name}: share reviewed case files through Google Drive")
            continue
        if path.is_symlink():
            problems.append(f"{name}: symlink in public files")
            continue
        if not path.is_file():
            problems.append(f"{name}: tracked file is missing")
            continue
        size = path.stat().st_size
        total += size
        if size > 50 * 1024 * 1024:
            problems.append(f"{name}: files over 50 MiB must be hosted outside Git")
        if path.suffix not in {".md", ".txt", ".py", ".json", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8")
        if personal_path.search(text):
            problems.append(f"{name}: personal machine path")
        if secret.search(text):
            problems.append(f"{name}: possible credential (value omitted)")
        if path.suffix == ".py":
            try:
                ast.parse(text, filename=name)
            except SyntaxError as error:
                problems.append(f"{name}:{error.lineno}: Python syntax error")
        if path.suffix == ".md":
            for link in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
                if link.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                target = (path.parent / link.split("#", 1)[0]).resolve()
                if not target.is_relative_to(ROOT):
                    problems.append(f"{name}: link leaves the repository")
                elif not target.exists():
                    problems.append(f"{name}: missing link {link}")
                elif target.is_file() and target.relative_to(ROOT).as_posix() not in public:
                    problems.append(f"{name}: link points to an excluded file: {link}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"Public tree OK: {len(names)} files, {total / 1024 / 1024:.2f} MiB")
    print("Published manifests, checksums and present case downloads verified.")
    print("Python syntax, local Markdown links, size and basic credential/path checks passed.")


if __name__ == "__main__":
    main()
