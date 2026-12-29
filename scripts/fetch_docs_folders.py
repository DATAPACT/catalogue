"""Synchronise public docs independently, keeping the previous copy on failure."""
import base64
import os
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from urllib.parse import quote

import requests
import yaml

CONFIG = Path("config/catalogue.yml")
OUTPUT = Path("output")
API = "https://api.github.com"


def safe_path(name):
    p = PurePosixPath(name)
    if not p.parts or p.is_absolute() or ".." in p.parts or ".git" in p.parts or "\\" in name:
        raise ValueError(f"Invalid path {name!r}")
    return p


def get_json(session, url):
    response = session.get(url, timeout=60)
    response.raise_for_status()
    return response.json()


def collect(session, org, tool):
    repo = tool["repo"]
    if len(safe_path(repo).parts) != 1:
        raise ValueError("Invalid repository name")
    root = safe_path(tool["docs_root"])
    url = f"{API}/repos/{org}/{repo}/git"
    ref = quote(tool["branch"], safe="")
    data = get_json(session, f"{url}/trees/{ref}:{quote(str(root))}?recursive=1")
    if data.get("truncated", True):
        raise ValueError("Incomplete documentation tree")
    blobs = {}
    for item in data["tree"]:
        if item["type"] == "tree":
            continue
        if item["type"] != "blob" or item["mode"] == "120000":
            raise ValueError(f"Unsupported entry: {item['path']}")
        blobs[safe_path(item["path"])] = item
    description = safe_path(tool["description"])
    if description not in blobs:
        raise ValueError(f"Missing mandatory description {description}")
    dest = OUTPUT / repo
    with TemporaryDirectory(dir=OUTPUT) as temp:
        stage = Path(temp) / "new"
        for path, item in blobs.items():
            blob = get_json(session, f"{url}/blobs/{item['sha']}")
            if blob.get("encoding") != "base64":
                raise ValueError(f"Unsupported encoding for {path}")
            content = base64.b64decode(blob["content"].replace("\n", ""), validate=True)
            if len(content) != item["size"]:
                raise ValueError(f"Incomplete download of {path}")
            target = stage / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        markdown = (stage / description).read_text(encoding="utf-8-sig")
        if not markdown.strip():
            raise ValueError("Empty mandatory description")
        for year, mapping in tool.get("releases", {}).items():
            for kind in ("summary", "technical"):
                name = safe_path(mapping[kind])
                if name not in blobs or not (stage / name).read_text(encoding="utf-8-sig").strip():
                    print(f"::warning::{repo} year {year} {kind} pending: {name}")

        # Temporary compatibility for the original index.html during preview.
        if PurePosixPath("README.html") not in blobs:
            response = session.post(f"{API}/markdown", timeout=60, json={
                "text": markdown, "mode": "gfm", "context": f"{org}/{repo}"})
            response.raise_for_status()
            if not response.content.strip():
                raise ValueError("Empty legacy HTML")
            (stage / "README.html").write_bytes(response.content)

        # No partial downloads reach the published directory.
        previous = Path(temp) / "previous"
        if dest.exists():
            dest.rename(previous)
        try:
            stage.rename(dest)
        except OSError:
            if previous.exists():
                previous.rename(dest)
            raise
    print(f"{repo}: synchronised {len(blobs)} source files")


def main():
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    OUTPUT.mkdir(exist_ok=True)
    failed = []
    with requests.Session() as session:
        session.headers.update({"Authorization": "Bearer " + os.environ["GITHUB_PAT"],
                                "Accept": "application/vnd.github+json"})
        for tool in config["tools"]:
            try:
                collect(session, os.environ["GITHUB_ORG"], tool)
            except Exception as exc:
                failed.append(tool["repo"])
                print(f"::error::{tool['repo']}: {exc}. Previous copy retained.")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as outputs:
            print("completed=true", file=outputs)
    if failed:
        raise SystemExit("Failed sources: " + ", ".join(failed))


if __name__ == "__main__":
    main()

