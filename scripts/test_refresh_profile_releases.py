import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree
from refresh_profile_releases import BEGIN, END, REPOS, refresh, select, splice

def release(repo, tag="v1.2.3", date="2026-12-03T13:10:00Z", preview=False, draft=False):
    return dict(tag_name=tag, published_at=date, prerelease=preview, draft=draft,
                html_url=f"https://github.com/{repo}/releases/tag/{tag}")

class ReleaseStripTests(unittest.TestCase):
    def test_stable_only_and_publication_date(self):
        repo = "OpenCoven/coven"
        src = [release(repo, date="2026-10-15T00:00:00Z"),
               release(repo, "v2.1.0", preview=True),
               release(repo, "v1.2.1", date="2026-11-01T00:00:00Z"),
               release(repo, "v3.0.0", draft=True)]
        self.assertEqual(select(repo, False, src)["tag"], "v1.2.1")

    def test_chat_preview_excludes_mutable_updater(self):
        repo = "OpenCoven/chat"
        self.assertEqual(select(repo, True, [release(repo, "updater", preview=True),
            release(repo, "v0.1.5", preview=True)]),
            {"tag": "v0.1.5", "published": "2026-12-03T13:10:00Z", "preview": True})

    def test_rejects_external_url(self):
        item = release("OpenCoven/chat")
        item["html_url"] = "https://example.com/fake"
        with self.assertRaises(ValueError):
            select("OpenCoven/chat", True, [item])

    def test_marker_fail_closed(self):
        for doc in ("plain", f"{BEGIN}\n{BEGIN}\n{END}", f"{END}\n{BEGIN}"):
            with self.assertRaises(ValueError):
                splice(doc, "replacement")

    def test_refresh_recovers_partial_errors_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            readme = root / "README.md"
            readme.write_text(f"preserve above\n\n{BEGIN}\nplaceholder\n{END}\n\npreserve below\n")
            def first(repo):
                return [release(repo, preview=repo.endswith("/chat"))]
            self.assertEqual(refresh(root, first), 0)
            cache = root / "assets/profile-releases/releases.json"
            saved = json.loads(cache.read_text())
            def second(repo):
                if repo == "OpenCoven/coven":
                    raise TimeoutError
                if repo == "OpenCoven/coven-code":
                    return []
                return [release(repo, "v1.2.4", preview=repo.endswith("/chat"))]
            self.assertEqual(refresh(root, second), 1)
            updated = json.loads(cache.read_text())
            self.assertEqual(saved["OpenCoven/coven"], updated["OpenCoven/coven"])
            self.assertNotIn("OpenCoven/coven-code", updated)
            self.assertTrue(readme.read_text().startswith("preserve above\n"))
            self.assertTrue(readme.read_text().endswith("preserve below\n"))
            self.assertIn('public preview', readme.read_text())
            self.assertIn('https://github.com/OpenCoven/coven-code/releases"', readme.read_text())
            for i in range(2):
                files = {p: p.stat().st_mtime_ns for p in root.rglob("*") if p.is_file()}
                self.assertEqual(refresh(root, second), 1)
                self.assertEqual(files, {p: p.stat().st_mtime_ns for p in files})
            svgs = list(cache.parent.glob('*.svg'))
            self.assertEqual(len(svgs), len(REPOS)*2)
            for p in svgs:
                root_node = ElementTree.parse(p).getroot()
                self.assertIn("viewBox", root_node.attrib)

    def test_total_failure_never_truncates(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "README.md"
            initial = f"{BEGIN}\nkeep me\n{END}\n"
            p.write_text(initial)
            def down(_):
                raise OSError
            self.assertEqual(refresh(root, down), len(REPOS))
            self.assertEqual(initial, p.read_text())
            self.assertFalse((root / "assets").exists())

if __name__ == "__main__":
    unittest.main()
