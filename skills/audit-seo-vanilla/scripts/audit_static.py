#!/usr/bin/env python3
"""Read-only SEO checks for a static build rooted at the public site prefix."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.titles = []
        self.capture = None
        self.text = []
        self.meta = {}
        self.canonicals = []
        self.headings = 0
        self.ids = set()
        self.links = []
        self.jsonld_errors = 0
        self.in_template = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "template":
            self.in_template += 1
        if self.in_template:
            return
        if tag == "html":
            self.lang = a.get("lang") or ""
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "h1":
            self.headings += 1
        if tag == "meta":
            name = (a.get("name") or "").lower()
            self.meta.setdefault(name, []).append(a.get("content") or "")
        rel = (a.get("rel") or "").lower().split()
        if tag == "link" and "canonical" in rel:
            self.canonicals.append(a.get("href") or "")
        if tag == "title" or (tag == "script" and a.get("type") == "application/ld+json"):
            self.capture, self.text = tag, []
        attribute = {
            "a": "href", "area": "href", "script": "src", "img": "src",
            "source": "src", "video": "src", "audio": "src", "track": "src",
        }.get(tag)
        if tag == "link" and set(rel) & {"stylesheet", "icon", "apple-touch-icon", "preload", "modulepreload"}:
            attribute = "href"
        if attribute and a.get(attribute):
            self.links.append(a[attribute])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self.capture is not None and not self.in_template:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "template" and self.in_template:
            self.in_template -= 1
            return
        if self.in_template or tag != self.capture:
            return
        data = "".join(self.text).strip()
        if tag == "title":
            self.titles.append(" ".join(data.split()))
        else:
            try:
                value = json.loads(data)
                if not isinstance(value, (dict, list)):
                    self.jsonld_errors += 1
            except ValueError:
                self.jsonld_errors += 1
        self.capture = None


def inside(path, root):
    path = path.resolve()
    return path if path.is_relative_to(root) else None


def local_target(raw, path, root, prefix):
    try:
        url = urlsplit(raw.strip())
    except ValueError:
        return None, "", "invalid-url"
    if url.scheme or url.netloc:
        return None, "", None
    decoded = unquote(url.path)
    if decoded.startswith("/"):
        if not prefix or not decoded.startswith(prefix):
            return None, "", "root-relative-outside-prefix"
        file = root / decoded[len(prefix):]
    else:
        file = path.parent / decoded if decoded else path
    file = inside(file, root)
    if file is None:
        return None, "", "outside-dist"
    if file.is_dir():
        file = file / "index.html"
    return file, unquote(url.fragment), None


def audit(root, mode, base_url, preview_header, deploy_prefix=None):
    pages, findings, titles = {}, [], {}
    prefix = deploy_prefix or (urlsplit(base_url).path if base_url else None)

    def finding(page, code, detail, severity="error"):
        findings.append({"page": page, "severity": severity, "code": code, "detail": detail})

    for path in sorted(root.rglob("*.html")):
        if inside(path, root) != path or not path.is_file():
            continue
        name = path.relative_to(root).as_posix()
        page = Page()
        try:
            page.feed(path.read_text(encoding="utf-8"))
            page.close()
        except (OSError, UnicodeError) as exc:
            finding(name, "unreadable-html", str(exc))
            continue
        pages[path] = page
        if len(page.titles) != 1 or not page.titles[0]:
            finding(name, "title", "Expected one nonempty title.")
        else:
            titles[name] = page.titles[0].casefold()
        descriptions = page.meta.get("description", [])
        if len(descriptions) != 1 or not descriptions[0].strip():
            finding(name, "description", "Expected one nonempty meta description.")
        if not page.lang.strip():
            finding(name, "lang", "Missing html lang.")
        if page.headings != 1:
            finding(name, "h1", f"Expected one H1; got {page.headings}.")
        robots = " ".join(page.meta.get("robots", []))
        googlebot = " ".join(page.meta.get("googlebot", []))
        general_noindex = bool(re.search(r"\b(?:noindex|none)\b", robots, re.I))
        google_noindex = bool(re.search(r"\b(?:noindex|none)\b", googlebot, re.I))
        if mode == "preview" and not (general_noindex or preview_header):
            finding(name, "preview-indexable", "Missing general robots noindex (or a verified header).")
        if mode == "production" and (general_noindex or google_noindex):
            finding(name, "production-noindex", "Unexpected noindex on a production page expected to index.")
        if len(page.canonicals) != 1 and (mode == "production" or page.canonicals):
            finding(name, "canonical-count", "Expected a single canonical on production; preview may omit it.")
        elif page.canonicals:
            try:
                candidate = urlsplit(page.canonicals[0])
                base = urlsplit(base_url) if base_url else None
                valid = candidate.scheme in ("http", "https") and candidate.hostname and not candidate.fragment
                valid = valid and (not base or (candidate.scheme, candidate.netloc) == (base.scheme, base.netloc)
                    and candidate.path.startswith(base.path))
            except ValueError:
                valid = False
            if not valid:
                finding(name, "canonical-url", "Canonical must be absolute and under the approved production origin/prefix if provided.")
            elif mode == "preview" and not base_url:
                finding(name, "canonical-review", "Verify this preview canonical never points to the reference site.", "warning")
        if page.jsonld_errors:
            finding(name, "invalid-jsonld", f"{page.jsonld_errors} JSON-LD blocks are invalid JSON or not objects/arrays.")
    counts = Counter(titles.values())
    for name, title in titles.items():
        if counts[title] > 1:
            finding(name, "duplicate-title", "Another page has the same title.", "warning")
    if not pages:
        finding(".", "no-pages", "No readable HTML pages.")
    for path, page in pages.items():
        name = path.relative_to(root).as_posix()
        for link in sorted(set(page.links)):
            target, fragment, error = local_target(link, path, root, prefix)
            if error:
                finding(name, error, link)
            elif target is not None and (not target.is_file() or inside(target, root) is None):
                finding(name, "broken-local-link", link)
            elif target in pages and fragment and fragment not in pages[target].ids and not fragment.startswith(":~:"):
                finding(name, "broken-local-anchor", link)
    return {"mode": mode, "pages": len(pages), "findings": findings,
            "errors": sum(item["severity"] == "error" for item in findings)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    parser.add_argument("--mode", choices=("preview", "production"), default="preview")
    parser.add_argument("--base-url", help="Approved production root URL, with trailing slash.")
    parser.add_argument("--deploy-prefix", help="Override local root-relative URL mapping, e.g. /library-ui/sample/dist/.")
    parser.add_argument("--preview-header-noindex", action="store_true", help="Already verified deployed X-Robots-Tag: noindex.")
    args = parser.parse_args()
    if not args.dist.is_dir():
        parser.error("dist must be an existing directory")
    if args.base_url:
        base = urlsplit(args.base_url)
        if base.scheme not in ("http", "https") or not base.hostname or not base.path.endswith("/") or base.query or base.fragment:
            parser.error("base-url must be an absolute HTTP(S) URL with a trailing slash and no query/fragment")
    if args.mode == "production" and not args.base_url:
        parser.error("production requires --base-url")
    if args.mode == "production" and args.preview_header_noindex:
        parser.error("--preview-header-noindex is for previews only")
    if args.deploy_prefix and not re.fullmatch(r"/(?:[^?#/]+/)*", args.deploy_prefix):
        parser.error("deploy-prefix must begin and end with / and contain no query/fragment")
    report = audit(args.dist.resolve(), args.mode, args.base_url, args.preview_header_noindex, args.deploy_prefix)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(report["errors"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
