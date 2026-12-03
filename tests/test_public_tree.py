"""Check the published manifest for empty, partial, and corrupt downloads."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "public_tree", Path(__file__).resolve().parents[1] / "tools/check_public_tree.py")
public_tree = importlib.util.module_from_spec(spec)
spec.loader.exec_module(public_tree)


class ManifestTests(unittest.TestCase):
    def test_download_is_optional_but_must_match_when_present(self):
        content = b"scene"
        digest = hashlib.sha256(content).hexdigest()
        entries = [{"file": "scene.blend", "sha256": digest, "bytes": len(content)}]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sums = root / "SHA256SUMS"
            sums.write_text(f"{digest}  scene.blend\n")
            path = root / "scene.blend"
            public_tree.check_manifest(root, entries, "file", root)
            path.write_bytes(content)
            public_tree.check_manifest(root, entries, "file", root)
            path.write_bytes(b"Scene")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                public_tree.check_manifest(root, entries, "file", root)
            path.write_bytes(content)
            sums.write_text("")
            with self.assertRaisesRegex(ValueError, "SHA256SUMS"):
                public_tree.check_manifest(root, entries, "file", root)
