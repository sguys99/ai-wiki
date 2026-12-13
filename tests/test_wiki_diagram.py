import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from xml.etree import ElementTree

from scripts.wiki_diagram import process


class DiagramTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.page = self.root / "wiki/agents/test.md"
        self.source = self.root / "sources/test.md"
        self.spec = self.root / "diagrams/test.json"
        self.svg = self.root / "wiki/assets/test/explanation.svg"
        for file in (self.page, self.source, self.spec):
            file.parent.mkdir(parents=True)
        self.page.write_text("## 방법\n\n![[assets/test/fig01.png]]\n")
        self.source.write_text("---\ntitle: 문서의 제목입니다\n---\n입력을 검사한다. 결과를 기록한다. 오류가 나면 재시도한다.")
        self.data = {
            "title": "검사와 기록",
            "summary": "입력을 검사한 뒤 결과를 기록한다.",
            "reference": "본문 2절",
            "steps": [
                {"label": "입력 <검사>", "detail": "A & B", "evidence": "입력을 검사한다"},
                {"label": "기록", "detail": "결과 저장", "evidence": "결과를 기록한다"},
            ],
        }

    def generate(self):
        self.spec.write_text(json.dumps(self.data))
        buf = io.StringIO()
        with redirect_stdout(buf):
            process(self.root, "test", write=True)
        return buf.getvalue()

    def test_flow(self):
        process(self.root, "test")  # 기존 문서
        block = self.generate()
        self.assertIn("*위키 해설.", block)
        self.assertIn("본문 2절", block)
        self.assertIn("입력 <검사>", list(ElementTree.parse(self.svg).getroot().itertext()))
        self.page.write_text(self.page.read_text() + "\n" + block)
        process(self.root, "test")
        original = self.svg.read_bytes()
        self.generate()
        self.assertEqual(original, self.svg.read_bytes())
        self.svg.write_text("수동으로 작성한 그림")
        with self.assertRaises(ValueError):
            process(self.root, "test")
        with self.assertRaises(ValueError):
            self.generate()
        self.assertEqual(self.svg.read_text(), "수동으로 작성한 그림")

    def test_loop_and_branches(self):
        self.data["loop"] = {"to": 1, "label": "실패 시", "evidence": "오류가 나면 재시도한다"}
        self.generate()
        self.assertIn("실패 시", self.svg.read_text())
        for target in (0, 2, True):
            self.data["loop"]["to"] = target
            with self.assertRaises(ValueError):
                self.generate()
        self.data["branches"] = self.data["steps"]
        with self.assertRaises(ValueError):
            self.generate()
        del self.data["loop"]
        self.data["steps"] = self.data["steps"][:1]
        self.generate()
        self.assertIn("분기", self.svg.read_text())
        ElementTree.parse(self.svg)

    def test_evidence_and_limits(self):
        for bad in ("", "근거가 없는 단계", "문서의 제목입니다", None):
            self.data["steps"][0]["evidence"] = bad
            with self.assertRaises(ValueError):
                self.generate()
        self.data["steps"][0]["evidence"] = "입력을 검사한다"
        self.data["steps"][0]["detail"] = "긴 문장" * 20
        with self.assertRaises(ValueError):
            self.generate()
        self.assertFalse(self.svg.exists())
        with self.assertRaises(ValueError):
            process(self.root, "../test", write=True)

    def test_broken_connections(self):
        block = self.generate()
        for bad in ("", block * 2, block.splitlines()[0], block.replace("/test/", "/other/")):
            self.page.write_text(bad)
            with self.assertRaises(ValueError):
                process(self.root, "test")
        self.page.write_text(block)
        self.source.write_text("근거 변경")
        with self.assertRaises(ValueError):
            process(self.root, "test")
        self.spec.unlink()
        with self.assertRaises(FileNotFoundError):
            process(self.root, "test")
