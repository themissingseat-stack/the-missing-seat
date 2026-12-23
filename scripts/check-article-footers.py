"""Check the legal footer in staged articles or the articles changed between commits."""

import argparse
from html.parser import HTMLParser
from pathlib import PurePosixPath
import posixpath
import subprocess
from urllib.parse import urlsplit


LEGAL_PAGES = {"impressum.html", "datenschutz.html"}


class ArticleFooter(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = PurePosixPath(path)
        self.is_article = False
        self.in_footer = False
        self.links = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "main" and "article-page" in (attributes.get("class") or "").split():
            self.is_article = True
        if tag == "footer":
            self.in_footer = True
        if tag != "a" or not self.in_footer:
            return

        target = urlsplit(attributes.get("href") or "")
        if target.netloc and target.netloc not in {"themissingseat.org", "www.themissingseat.org"}:
            return
        if target.scheme not in {"", "http", "https"} or not target.path:
            return
        path = target.path
        if not path.startswith("/"):
            path = f"/{self.path.parent}/{path}"
        self.links.add(posixpath.normpath(path).lstrip("/"))

    def handle_endtag(self, tag):
        if tag == "footer":
            self.in_footer = False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Compare this commit with --head instead of checking the index.")
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args()

    diff = ["git", "diff", "--name-only", "--diff-filter=AMR", "-z"]
    revisions = ["--cached"] if args.base is None else [args.base, args.head]
    paths = subprocess.check_output([*diff, *revisions, "--", "*.html"]).decode().split("\0")

    checked = 0
    failed = False
    for path in filter(None, paths):
        revision = "" if args.base is None else args.head
        html = subprocess.check_output(["git", "show", f"{revision}:{path}"]).decode()
        footer = ArticleFooter(path)
        footer.feed(html)
        footer.close()
        if not footer.is_article:
            continue
        checked += 1
        missing = LEGAL_PAGES - footer.links
        if missing:
            failed = True
            print(f"{path}: missing footer link(s): {', '.join(sorted(missing))}")

    print(f"Checked legal footers on {checked} changed article(s).")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
