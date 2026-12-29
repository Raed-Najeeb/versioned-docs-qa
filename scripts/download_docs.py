import shutil
import subprocess
from pathlib import Path

REPO_URL = "https://github.com/pydantic/pydantic"
VERSIONS = ["v1.10.27", "v2.14.4"]

def clone(version: str) -> Path:
    target = Path("data/repos") / version
    if not target.exists():
        subprocess.run(
            ["git", "clone", "--depth", "1", "--branch", version,
            REPO_URL, str(target)],
        check=True,
    )
    return target

def copy_docs(repo: Path, version:str) -> int:
    source = repo / "docs"
    destination = Path("data/raw") / version
    count = 0
    for file in source.rglob("*.md") :
        output = destination / file.relative_to(source)
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, output)
        count += 1
    return count

def main() -> None:
    for version in VERSIONS:
        repo = clone(version)
        count = copy_docs(repo, version)
        print(f"{version}: copied {count} files")

if __name__ == "__main__" :
    main()