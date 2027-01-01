import tarfile
import tempfile
import unittest
from pathlib import Path
from super_compress import make_archive, normalize_output


class ArchiveTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp, "sample.txt")
            source.write_bytes(b"hello")
            for method in ("gzip", "xz"):
                target = normalize_output(str(Path(tmp, "result")), method)
                make_archive([str(source)], target, method, 1)
                with tarfile.open(target) as archive:
                    self.assertEqual(archive.extractfile(source.name).read(), b"hello")
                with self.assertRaises(FileExistsError):
                    make_archive([str(source)], target, method, 1)

    def test_nested_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                make_archive([tmp], str(Path(tmp, "out.tar.gz")), "gzip", 1)
