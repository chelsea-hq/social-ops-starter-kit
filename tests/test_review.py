import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_approval_gallery as gallery


class ReviewFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.review = self.root / "content" / "review"
        (self.review / "assets").mkdir(parents=True)
        self.asset = self.review / "assets" / "sample.svg"
        self.asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>Hello</text></svg>')


class ReviewRegressionTests(ReviewFixture):
    def test_changed_bytes_change_review_revision(self):
        before = gallery.load_assets(self.review)[0].get("revision")
        self.asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>Changed</text></svg>')
        after = gallery.load_assets(self.review)[0].get("revision")
        self.assertNotEqual(before, after, "A replaced asset must lose its previous approval")

    def test_brand_and_batch_have_separate_storage(self):
        def key(brand, title):
            page = gallery.build_page([], brand=brand, title=title)
            match = re.search(r'"storageKey"\s*:\s*"([^"]+)"', page)
            return match.group(1) if match else re.search(r'const KEY = "([^"]+)"', page).group(1)
        self.assertEqual(len({key("A", "Launch"), key("B", "Launch"), key("A", "Weekly")}), 3)

    def test_brand_preview_preserves_campaign_manifest(self):
        manifest = '[{"id":"campaign","path":"assets/sample.svg"}]\n'
        (self.review / "assets.json").write_text(manifest)
        shutil.copytree(ROOT / "scripts", self.root / "scripts")
        shutil.copytree(ROOT / "brand", self.root / "brand")
        result = subprocess.run([sys.executable, str(self.root / "scripts/render_brand_graphics.py"),
                                 "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.review / "assets.json").exists(), "Existing review manifests must survive")
        self.assertEqual((self.review / "assets.json").read_text(), manifest)
        self.assertTrue(self.asset.exists())


class GalleryBoundaryTests(ReviewFixture):
    def manifest(self, entries):
        (self.review / 'assets.json').write_text(json.dumps(entries))
        return gallery.load_assets(self.review)

    def test_same_stem_in_different_folders_gets_unique_id(self):
        other = self.review / 'assets' / 'second' / 'sample.svg'
        other.parent.mkdir()
        other.write_text(self.asset.read_text())
        assets = gallery.load_assets(self.review)
        self.assertEqual(len({asset['id'] for asset in assets}), 2)

    def test_duplicate_ids_rejected(self):
        with self.assertRaisesRegex(ValueError, 'unique id'):
            self.manifest([{'id': 'same', 'path': 'assets/sample.svg'}] * 2)

    def test_external_traversal_and_symlink_paths_rejected(self):
        for path in ('javascript:alert(1)', 'https://example.com/x.png', '//example.com/x.png', '../../../private.txt'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.manifest([{'path': path}])
        outside = self.root / 'private.txt'
        outside.write_text('Private text')
        (self.review / 'assets' / 'link.txt').symlink_to(outside)
        with self.assertRaises(ValueError):
            self.manifest([{'path': 'assets/link.txt'}])

    def test_blog_is_escaped_and_included_in_full(self):
        blog = self.root / 'content' / 'drafts' / 'newsletter.md'
        blog.parent.mkdir()
        content = '# Hello\n<script>alert("x")</script>\nLast paragraph'
        blog.write_text(content)
        assets = self.manifest([{'path': '../drafts/newsletter.md', 'caption': 'Read this'}])
        self.assertEqual(assets[0]['text'], content)
        page = gallery.build_page(assets, brand='A', title='Launch', review_dir=self.review)
        self.assertNotIn('<script>alert("x")</script>', page)
        payload = re.search(r'<script id="review-data" type="application/json">(.*?)</script>', page, re.S).group(1)
        self.assertEqual(json.loads(payload)['assets'][0]['text'], content)

    def test_encoded_dashes_in_metadata_text_and_svg_are_flagged(self):
        self.asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>A&#8212;B</text></svg>')
        item = self.manifest([{'path': 'assets/sample.svg', 'caption': 'A &ndash; B'}])[0]
        self.assertTrue(any('em dash' in issue for issue in item['issues']))
        self.assertTrue(any('en dash' in issue for issue in item['issues']))
        self.assertEqual(gallery.copy_issues('Well-made copy. One clear idea.', 'Copy'), [])

    def test_legal_cli_flags_are_not_prose_dashes(self):
        self.assertEqual(gallery.copy_issues('Run tool --help\n---\nCopy.', 'Copy'), [])

    def test_missing_asset_stays_reviewable_with_error(self):
        item = self.manifest([{'path': 'assets/missing.png'}])[0]
        self.assertIn('File is missing', item['issues'][0])

    def test_captions_and_brand_separate_revision_or_scope(self):
        a = self.manifest([{'path': 'assets/sample.svg', 'caption': 'First'}])[0]
        b = self.manifest([{'path': 'assets/sample.svg', 'caption': 'Second'}])[0]
        self.assertNotEqual(a['revision'], b['revision'])

    def test_nonexistent_manifest_does_not_fall_back_to_all_brands(self):
        with self.assertRaisesRegex(ValueError, 'does not exist'):
            gallery.load_assets(self.review, 'selected-brand.json')

    def test_paths_with_spaces_and_fragments_are_encoded(self):
        weird = self.review / 'assets' / 'image #1.svg'
        weird.write_text(self.asset.read_text())
        item = self.manifest([{'path': 'assets/image #1.svg'}])[0]
        self.assertIn('image%20%231.svg', item['url'])

    def test_opener_uses_local_file_and_handles_failure(self):
        from unittest.mock import patch
        with patch.object(gallery.webbrowser, 'open', return_value=True) as opener:
            self.assertTrue(gallery.open_review(self.review / 'index.html'))
            opener.assert_called_once_with((self.review / 'index.html').resolve().as_uri(), new=2)
        with patch.object(gallery.webbrowser, 'open', side_effect=OSError('no browser')):
            self.assertFalse(gallery.open_review(self.review / 'index.html'))

    def test_installer_includes_gallery_and_preserves_existing_files(self):
        subprocess.run([sys.executable, str(ROOT / 'scripts/install_skills.py'), str(self.root)], check=True, capture_output=True)
        for source in (ROOT / 'scripts/review').glob('*'):
            self.assertEqual((self.root / 'scripts/review' / source.name).read_bytes(), source.read_bytes())
        command = [sys.executable, str(self.root / 'scripts/build_approval_gallery.py'), '--root', str(self.root)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.review / 'index.html').is_file())
        custom = self.root / 'scripts/review/gallery.css'
        custom.write_text('custom CSS')
        subprocess.run([sys.executable, str(ROOT / 'scripts/install_skills.py'), str(self.root)], check=True, capture_output=True)
        self.assertEqual(custom.read_text(), 'custom CSS')

class ReviewSecurityRegressionTests(ReviewFixture):
    def test_raw_svg_is_never_an_original_navigation_target(self):
        self.asset.write_text('<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"><script>alert(1)</script></svg>')
        item = gallery.load_assets(self.review)[0]
        self.assertFalse(item.get('canOpenOriginal', True))

    def test_builder_demo_and_graphics_refuse_symlink_outputs(self):
        shutil.copytree(ROOT / 'scripts', self.root / 'scripts')
        shutil.copytree(ROOT / 'brand', self.root / 'brand')
        targets = [('build_approval_gallery.py', 'index.html'),
                   ('run_demo.py', 'assets/demo-content-flow.svg'),
                   ('render_brand_graphics.py', 'assets/brand-preview/default/quote-card-1080.svg')]
        for script, relative in targets:
            with self.subTest(script=script):
                sentinel = self.root / ('outside-' + script + '.txt')
                sentinel.write_text('DO NOT OVERWRITE')
                destination = self.review / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.symlink_to(sentinel)
                result = subprocess.run([sys.executable, str(self.root / 'scripts' / script), '--root', str(self.root)], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(sentinel.read_text(), 'DO NOT OVERWRITE')
                destination.unlink()
