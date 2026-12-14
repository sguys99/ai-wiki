import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from xml.etree import ElementTree

from scripts.wiki_diagram import ROOT, generate, process, render, validate


class LayoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paths = list((ROOT / "docs/diagram-mockups/examples").glob("*.json"))
        paths.append(ROOT / "diagrams/llmsresearch-paperbanana.json")
        cls.paths = {json.loads(p.read_text())["layout"]: p for p in paths}

    def test_examples_and_sources(self):
        for layout, count in {"architecture": 1, "process": 4, "comparison": 4, "interaction": 2}.items():
            with self.subTest(layout=layout):
                spec, svg = generate(ROOT, self.paths[layout])
                self.assertEqual(svg, render(spec))
                root = ElementTree.fromstring(svg)
                self.assertEqual(root.get("data-layout"), layout)
                views = root.findall(".//{*}g[@aria-label]")
                self.assertEqual(len(views), count)
                self.assertEqual(views[-1].get("class"), "initial")
                self.assertEqual(len({v.get("aria-label") for v in views}), count)
                self.assertNotIn("위키 해설", svg)
                self.assertNotIn("<script", svg)
                self.assertIn("#984c00", render(spec, physical=True))
                with self.assertRaisesRegex(ValueError, "근거"):
                    validate(spec, "")

    def test_bad_connections(self):
        for layout, field, value in [
            ("architecture", ("input", "to"), 5),
            ("architecture", ("components", 0, "icon"), "<svg>"),
            ("process", ("queries", 0, "to"), "없는 항목"),
            ("comparison", ("samples", 0), [999, 0]),
            ("comparison", ("methods", 0, "points"), [[45, 25], [45, 25]]),
            ("interaction", ("messages",), ["하나"]),
            ("interaction", ("feedback", "to"), True),
            ("interaction", ("feedback", "to"), 3),
            ("interaction", ("layout",), "unknown"),
        ]:
            with self.subTest(layout=layout, field=field):
                file = self.paths[layout]
                spec = json.loads(file.read_text())
                node = spec
                for key in field[:-1]:
                    node = node[key]
                node[field[-1]] = value
                with self.assertRaises(ValueError):
                    validate(spec, (ROOT / "sources" / (file.stem + ".md")).read_text())

    def test_comparison_uses_nearest_points_and_escapes_labels(self):
        spec, _ = generate(ROOT, self.paths["comparison"])
        spec["methods"][0]["label"] = "<A & B>"
        root = ElementTree.fromstring(render(spec))
        initial = root.find(".//{*}g[@id='view-1']")
        self.assertEqual(initial.get("aria-label"), "입력 [92, 112], <A & B> [69, 128], FSQ [112, 132]")
        self.assertIn("<A & B>", list(initial.itertext()))

    def test_non_geometric_comparison(self):
        spec, _ = generate(ROOT, self.paths["comparison"])
        del spec["samples"]
        for method, icon in zip(spec["methods"], ("serial", "parallel")):
            del method["points"]
            method.update(label=icon, evidence="두 작업을 실행한다", stages=[
                {"label": "입력", "icon": "document"}, {"label": "작업", "icon": icon}])
        validate(spec, "두 작업을 실행한다")
        root = ElementTree.fromstring(render(spec))
        self.assertEqual(len(root.findall(".//{*}g[@aria-label]")), 1)
        self.assertIn("parallel", list(root.itertext()))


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
        self.assertEqual(block, "![[assets/test/explanation.svg]]\n*입력을 검사한 뒤 결과를 기록한다. (본문 2절)*\n")
        self.assertNotIn("위키 해설", self.svg.read_text())
        self.assertNotIn("흐름", self.svg.read_text())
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
        self.assertNotIn("위키 해설", self.svg.read_text())
        self.assertNotIn("반복", self.svg.read_text())
        for rect in ElementTree.parse(self.svg).iter("{http://www.w3.org/2000/svg}rect"):
            self.assertNotIn("stroke", rect.attrib)
        for target in (0, 2, True):
            self.data["loop"]["to"] = target
            with self.assertRaises(ValueError):
                self.generate()
        self.data["branches"] = self.data["steps"]
        with self.assertRaises(ValueError):
            self.generate()
        del self.data["loop"]
        self.data["steps"] = self.data["steps"][:1]
        with self.assertRaisesRegex(ValueError, "condition"):
            self.generate()
        self.source.write_text("입력을 검사한다. 오류가 있으면 재시도한다. 오류가 없으면 기록한다.")
        self.data["branches"] = [
            {"condition": "오류 있음", "detail": "재시도", "evidence": "오류가 있으면 재시도한다"},
            {"condition": "오류 없음", "detail": "기록", "evidence": "오류가 없으면 기록한다"},
        ]
        self.generate()
        labels = list(ElementTree.parse(self.svg).getroot().itertext())
        self.assertIn("오류 있음", labels)
        self.assertIn("오류 없음", labels)
        self.assertNotIn("분기", self.svg.read_text())
        self.data["branches"][1]["condition"] = "오류 있음"
        with self.assertRaisesRegex(ValueError, "조건"):
            self.generate()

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
