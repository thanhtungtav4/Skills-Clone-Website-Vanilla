import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/audit-seo-vanilla/scripts/audit_static.py"


class AuditTest(unittest.TestCase):
    def fixture(self, root, filename, *, title="Mẫu gốc", extra_head="", body=""):
        p = root / filename
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'<!doctype html><html lang="vi"><head><title>{title}</title>'
                     f'<meta name="description" content="Mô tả mẫu">{extra_head}</head>'
                     f'<body><h1>{title}</h1>{body}</body></html>', encoding="utf8")

    def run_audit(self, path, *args):
        result = subprocess.run([sys.executable, str(SCRIPT), str(path), *args],
                                capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout)

    def test_preview_under_pages_prefix(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            noindex = '<meta name="robots" content="noindex, follow">'
            self.fixture(root, "index.html", extra_head=noindex,
                         body='<a href="/library-ui/mau/dist/detail/#intro">Chi tiết</a>')
            self.fixture(root, "detail/index.html", title="Chi tiết", extra_head=noindex,
                         body='<p id="intro">Intro</p><template><a href="not-yet-populated.html"></a></template>')
            code, report = self.run_audit(root, "--deploy-prefix", "/library-ui/mau/dist/")
            self.assertEqual(code, 0, report)
            self.assertEqual(report["pages"], 2)

    def test_indexable_preview_and_bad_assets(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root, "index.html", extra_head='<script type="application/ld+json">{oops}</script>',
                         body='<img src="assets/missing.webp"><a href="#missing">Anchor</a>'
                              '<link rel="stylesheet" href="/assets/style.css">')
            code, report = self.run_audit(root)
            self.assertEqual(code, 1)
            self.assertEqual({item["code"] for item in report["findings"]},
                             {"preview-indexable", "invalid-jsonld", "root-relative-outside-prefix",
                              "broken-local-link", "broken-local-anchor"})

    def test_production_rules_and_duplicates(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root, "index.html", extra_head='<meta name="googlebot" content="noindex">'
                         '<link rel="canonical" href="https://reference.example/shop/">')
            self.fixture(root, "about.html", extra_head=
                         '<link rel="canonical" href="https://owned.example/shop/about.html">')
            code, report = self.run_audit(root, "--mode", "production", "--base-url", "https://owned.example/shop/")
            self.assertEqual(code, 1)
            self.assertEqual({item["code"] for item in report["findings"]},
                             {"production-noindex", "canonical-url", "duplicate-title"})


if __name__ == "__main__":
    unittest.main()
