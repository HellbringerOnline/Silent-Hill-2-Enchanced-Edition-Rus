from __future__ import annotations
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("check_translation", Path(__file__).resolve().parents[1] / "tools/check_translation.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


def message(name, values):
    parts = [f"# \x60{name}.mes\x60\n\n- Строк: **{len(values)}**.\n"]
    for index, value in enumerate(values):
        parts.append(f"## \x60{name}[{index:04d}]\x60\n")
        for field in CHECK.REQUIRED_FIELDS:
            content = value if field == "Перевод" else "Source"
            parts.append(f"**{field}**\n\n~~~text\n{content}\n~~~\n")
        parts.append("**Статус:** \x60унаследован\x60\n")
    return "\n".join(parts)


def snapshot(root):
    return {str(p.relative_to(root)): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in root.rglob("*") if p.is_file()}


class StructureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sh2-validator-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("translation/messages/a.md", message("a", ["Первое", "Второе"]))
        self.write("translation/messages/b.md", message("b", ["Третье"]))
        self.write("translation/messages/empty.md", message("empty", []))
        self.write("translation/MESSAGE-INDEX.md",
                   "| MES | Строк | Контекст |\n| --- | --- | --- |\n"
                   "| [a](messages/a.md) | 2 | глава |\n"
                   "| [b](messages/b.md) | 1 | глава |\n"
                   "| [empty](messages/empty.md) | 0 | пустой ресурс |\n")
        self.write("translation/context/STORY/01-test.md", '# Глава\n\n<a id="scene"></a>\n\n## Сцена\n\nОбъяснение функции.\n')
        self.write("translation/context/COVERAGE.md",
                   "| MES | Адреса | Контекст | Назначение | Основание |\n| --- | --- | --- | --- | --- |\n"
                   "| a | 0000–0001 | [Сцена](STORY/01-test.md#scene) | диалог | исходный текст |\n"
                   "| b | 0000 | [Сцена](STORY/01-test.md#scene) | действие | исходный текст |\n"
                   "| empty | — | [Сцена](STORY/01-test.md#scene) | пустой MES | отсутствуют адреса |\n")

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def replace(self, name, old, new):
        path = self.root / name
        path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")

    def validate(self):
        return CHECK.validate(self.root, expected_files=3, expected_addresses=3, expected_chapters=1)

    def test_valid_corpus_and_translation_edit_have_no_outputs_or_context_changes(self):
        self.assertEqual(self.validate()[0], [])
        context_before = snapshot(self.root / "translation/context")
        self.replace("translation/messages/a.md", "Первое", "Уточнённая формулировка")
        before = snapshot(self.root)
        errors, stats = self.validate()
        self.assertEqual(errors, [])
        self.assertEqual(stats["addresses"], 3)
        self.assertEqual(snapshot(self.root), before)
        self.assertEqual(snapshot(self.root / "translation/context"), context_before)

    def test_header_index_and_file_contracts(self):
        for replacement in [
            ("translation/messages/a.md", "# \x60a.mes\x60", "# \x60wrong.mes\x60", "заголовок"),
            ("translation/messages/a.md", "- Строк: **2**.", "- Строк: **99**.", "объявлено"),
            ("translation/MESSAGE-INDEX.md", "| 2 |", "| 99 |", "Индекс"),
        ]:
            with self.subTest(replacement=replacement):
                file, old, new, expected = replacement
                self.replace(file, old, new)
                self.assertTrue(any(expected in e for e in self.validate()[0]))
                self.replace(file, new, old)
        (self.root / "translation/messages/empty.md").rename(self.root / "translation/messages/foreign.md")
        self.assertTrue(any("Состав" in e for e in self.validate()[0]))

    def test_redistribution_with_same_total_fails_per_mes_counts(self):
        self.write("translation/messages/a.md", message("a", ["Первое"]))
        self.write("translation/messages/b.md", message("b", ["Третье", "Второе"]))
        errors, stats = self.validate()
        self.assertEqual(stats["addresses"], 3)
        self.assertTrue(any("по индексу" in e for e in errors))

    def test_missing_duplicate_and_foreign_addresses(self):
        source = message("a", ["Первое", "Второе"])
        for text in [source.replace("[0001]", "[0002]"), source.replace("[0001]", "[0000]"),
                     source.replace("a[0001]", "b[0001]")]:
            with self.subTest(text=text[-100:]):
                self.assertTrue(CHECK.parse_message(text, "a")[1])

    def test_labels_status_and_fences_cannot_be_spoofed(self):
        source = message("a", ["Первое"])
        cases = [
            source.replace("**English**", "Комментарий упоминает **English**"),
            source.replace("**Статус:**", "**Статус:** \x60готово\x60\n\n**Статус:**"),
            source.replace("~~~text", "~~~text", 1).replace("\n~~~\n", "\n", 1),
            source.replace("**English**", "**English**\n\n~~~text\nExtra\n~~~\n\n**English**"),
            source.replace("\x60унаследован\x60", "\x60несуществующий\x60"),
            source.replace("**Статус:** \x60унаследован\x60", "**Статус:** \x60унаследован\x60\n\n**Комментарий**\nПосле статуса"),
        ]
        for text in cases:
            with self.subTest(text=text[-100:]):
                self.assertTrue(CHECK.parse_message(text, "a")[1])
        # An example of a status inside source text is not metadata.
        text = source.replace("Source", "**Статус:** \x60готово\x60", 1)
        self.assertEqual(CHECK.parse_message(text, "a")[1], [])

    def test_empty_text_and_unaligned_japanese_preamble_are_legal(self):
        text = message("a", [""])
        preamble = "\n## Невыровненный японский источник\n\n### \x60JP[0000]\x60\n\n**日本語**\n\n~~~text\n日本語\n~~~\n\n"
        text = text.replace("## \x60a[0000]\x60", preamble + "## \x60a[0000]\x60")
        self.assertEqual(CHECK.parse_message(text, "a")[1], [])

    def test_en_variant_requires_a_real_reason(self):
        source = message("a", ["Первое"])
        addition = "**EN-вариант**\n\n~~~text\nVariant\n~~~\n\n"
        text = source.replace("**Статус:**", addition + "**Статус:**")
        self.assertTrue(any("без причины" in e for e in CHECK.parse_message(text, "a")[1]))
        text = text.replace("**Статус:**", "**Причина**\n\nРазличается ответ на предыдущий вопрос.\n\n**Статус:**")
        self.assertEqual(CHECK.parse_message(text, "a")[1], [])

    def test_coverage_gaps_overlaps_bounds_and_empty_file(self):
        name = "translation/context/COVERAGE.md"
        for old, new in [("0000–0001", "0001"), ("0000–0001", "0000–9999"),
                         ("| empty | — |", "| empty | 0000 |")]:
            with self.subTest(new=new):
                self.replace(name, old, new)
                self.assertTrue(self.validate()[0])
                self.replace(name, new, old)
        text = (self.root / name).read_text(encoding="utf-8")
        self.write(name, text + "| a | 0001 | [Сцена](STORY/01-test.md#scene) | повтор | текст |\n")
        self.assertTrue(any("перекрытие" in e for e in self.validate()[0]))

    def test_missing_link_and_anchor_are_rejected(self):
        name = "translation/context/COVERAGE.md"
        for old, new in [("#scene", "#missing"), ("01-test.md", "missing.md")]:
            with self.subTest(new=new):
                self.replace(name, old, new)
                self.assertTrue(any("не найден" in e for e in self.validate()[0]))
                self.replace(name, new, old)
        self.write("translation/context/nested.md", "[a[0000]](STORY/01-test.md#missing)")
        self.assertTrue(any("не найден якорь" in e for e in self.validate()[0]))

    def test_archives_and_git_are_not_inputs(self):
        self.write("archive/unpacked/broken.md", "[broken](nonexistent)\n~~~\n")
        self.write(".git/hidden.md", "[broken](nonexistent)")
        (self.root / "archive/unreadable.zip").write_bytes(b"Not a ZIP")
        self.assertEqual(self.validate()[0], [])


if __name__ == "__main__":
    unittest.main()
