import io
import pathlib
import sys
import tarfile
import tempfile
import tomllib
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import cmake_changes  # noqa: E402
import merge_checks  # noqa: E402


def check(**changes):
    return {
        "name": "fmt", "version": "1.0.0", "platform": "linux-x86_64", "ok": True,
        "checked": "2026-01-01T00:00:00Z", **changes,
    }


class MergeChecks(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.index = pathlib.Path(self.dir.name)
        file = self.index / merge_checks.index_path("fmt")
        file.parent.mkdir(parents=True)
        file.write_text('[[version]]\nversion = "1.0.0"\n')

    def tearDown(self):
        self.dir.cleanup()

    def test_paths(self):
        self.assertEqual(merge_checks.index_path("fmt"), "3/f/fmt")
        self.assertEqual(merge_checks.index_path("zlib"), "zl/ib/zlib")
        self.assertEqual(merge_checks.index_path("acme/zlib"), "scopes/acme/zlib")

    def test_the_last_result_counts(self):
        merged = merge_checks.merge(self.index, [check()], [check(ok=False), check(platform="macos-aarch64")])
        self.assertEqual([c["ok"] for c in merged], [False, True])
        self.assertEqual(tomllib.loads(merge_checks.to_toml(merged))["check"], merged)

    def test_only_what_the_index_has(self):
        bad = [
            check(name="other"), check(version="2.0.0"), check(name="../fmt"), check(platform='x"\n[a]'),
            check(ok="yes"), check(checked="soon"), {}, "text",
        ]
        self.assertEqual(merge_checks.merge(self.index, [], bad), [])


class CMakeChanges(unittest.TestCase):
    def test_the_top_file(self):
        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode="w:gz") as archive:
            for name, text in (("a-1/sub/CMakeLists.txt", b"sub"), ("a-1/CMakeLists.txt", b"top")):
                member = tarfile.TarInfo(name)
                member.size = len(text)
                archive.addfile(member, io.BytesIO(text))
        self.assertEqual(cmake_changes.top_cmake(data.getvalue()), "top")

    def test_the_code_block_stays_closed(self):
        text = cmake_changes.changes("a", "```\n@someone")
        self.assertIn("+@someone", text)
        self.assertNotIn("`", text)


if __name__ == "__main__":
    unittest.main()
