"""Transfer safety regression tests: never replace valid content on partial failure."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))
import os as _os, tempfile as _tempfile; _os.environ['LOCALAPPDATA'] = _tempfile.mkdtemp(prefix='udea-test-')  # never touch real sessions
spec = importlib.util.spec_from_file_location('refresh_safety', Path(__file__).parents[1] / 'scripts/refresh_materials.py')
refresh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(refresh)


class InterruptedResponse:
    headers = {'Content-Type': 'application/pdf', 'Content-Length': '12'}

    def __enter__(self):
        self.reads = 0
        return self

    def __exit__(self, *args):
        pass

    def read(self, size):
        self.reads += 1
        if self.reads == 1:
            return b'partial'
        raise KeyboardInterrupt


class TruncatedResponse(InterruptedResponse):
    def read(self, size):
        self.reads += 1
        return b'partial' if self.reads == 1 else b''


class TransferSafetyTests(unittest.TestCase):
    def run_failure(self, response, expected_exception):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            destination = root / 'module/week/lecture.pdf'
            destination.parent.mkdir(parents=True)
            destination.write_bytes(b'original course file')
            item = {'url': 'https://api.edulab.app/example.pdf', 'path': 'module/week/lecture.pdf'}
            old = dict(item, sha256=refresh.digest(destination))
            with patch.object(refresh, 'urlopen', return_value=response):
                with self.assertRaises(expected_exception):
                    refresh.transfer(item, old, root)
            self.assertEqual(destination.read_bytes(), b'original course file')
            self.assertEqual(list(root.rglob('*.part')), [])
            self.assertFalse((root / '_versions').exists())

    def test_ctrl_c_during_transfer_preserves_original(self):
        self.run_failure(InterruptedResponse(), KeyboardInterrupt)

    def test_truncated_response_preserves_original(self):
        self.run_failure(TruncatedResponse(), ValueError)


if __name__ == '__main__':
    unittest.main()
