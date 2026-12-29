# /// script
# requires-python = ">=3.11"
# ///

"""Push images to an orphan assets branch and print Markdown links pinned to the commit.

Usage: uv run --script publish_screenshots.py FOLDER IMAGE... [--remote origin] [--branch pr-assets]
Side effect: creates or fast-forwards BRANCH on REMOTE. The working tree, index,
and checked-out branch are left alone. The branch has no workflow files, so
pushing it does not start GitHub Actions push workflows.
"""

import argparse
import os
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import quote


def git(*args, env=None):
    result = subprocess.run(["git", *args], capture_output=True, text=True, env=env)
    if result.returncode:
        raise SystemExit(f"git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def web_url(remote_url):
    match = re.match(r"(?:\w+://)?(?:[^@/]+@)?([^/:]+)(?::\d+/|[:/])(.+?)(?:\.git)?/?$", remote_url)
    if not match:
        raise SystemExit(f"cannot derive a web URL from {remote_url!r}")
    return f"https://{match[1]}/{match[2]}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("images", nargs="+", type=Path)
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--branch", default="pr-assets")
    args = parser.parse_args()

    if len({image.name for image in args.images}) != len(args.images):
        raise SystemExit("image file names must be unique")
    missing = [str(image) for image in args.images if not image.is_file()]
    if missing:
        raise SystemExit(f"missing files: {', '.join(missing)}")

    base = web_url(git("remote", "get-url", args.remote))
    ref = f"refs/heads/{args.branch}"
    parent = []
    if git("ls-remote", args.remote, ref):
        git("fetch", "--quiet", "--no-tags", args.remote, ref)
        parent = [git("rev-parse", "FETCH_HEAD")]
        if git("ls-tree", "--full-tree", "--name-only", parent[0], ".github"):
            raise SystemExit(f"{args.branch} contains .github, so it is not an assets branch")

    folder = args.folder.strip("/")
    paths = [f"{folder}/{image.name}" for image in args.images]
    with tempfile.TemporaryDirectory() as temporary:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(temporary) / "index")}
        if parent:
            git("read-tree", parent[0], env=env)
        for image, path in zip(args.images, paths):
            blob = git("hash-object", "-w", "--no-filters", str(image))
            git("update-index", "--add", "--cacheinfo", f"100644,{blob},{path}", env=env)
        tree = git("write-tree", env=env)

    parents = [argument for sha in parent for argument in ("-p", sha)]
    commit = git("commit-tree", tree, *parents, "-m", f"docs: add screenshots for {folder} [skip ci]")
    git("push", "--quiet", args.remote, f"{commit}:{ref}")
    for image, path in zip(args.images, paths):
        print(f"![{image.stem}]({base}/blob/{commit}/{quote(path)}?raw=true)")


if __name__ == "__main__":
    main()
