"""Validate permanent Markdown without generating or changing files."""
from __future__ import annotations
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ENTRY_RE = re.compile(r"^## \x60([a-z0-9_]+)\[(\d{4})\]\x60$")
STATUS_RE = re.compile(r"^\*\*Статус:\*\* \x60([^\x60]+)\x60$")
LABEL_RE = re.compile(r"^\*\*([^*]+)\*\*$")
FENCE_RE = re.compile(r"^(~{3,}|\x60{3,})(.*)$")
LINK_RE = re.compile(r"\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]\((<[^>\n]+>|[^)\n]+)\)")
REQUIRED_FIELDS = ("English", "日本語", "Hellbringer", "Metallist", "Перевод")
OPTIONAL_FIELDS = {"EN-вариант", "Причина", "Смысл японского", "Комментарий"}
ALLOWED_STATUSES = {"унаследован", "предрелизный-черновик", "требует-решения",
                    "контекст-проверен", "готово", "техпроверено"}


def visible_lines(text, where, errors):
    result, fence, opening = [], None, 0
    for number, line in enumerate(text.splitlines(), 1):
        marker = FENCE_RE.fullmatch(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence, opening = marker[1], number
        else:
            result.append((number, line))
    if fence:
        errors.append(f"{where}:{opening}: незакрытое текстовое ограждение")
    return result


def parse_message(text, name):
    errors, entries = [], []
    lines = text.splitlines()
    visible = visible_lines(text, name, errors)
    if not lines or lines[0] != f"# \x60{name}.mes\x60":
        errors.append(f"{name}: неверный заголовок MES")
    declared = re.findall(r"(?m)^- Строк: \*\*(\d+)\*\*\.$", text)
    if len(declared) != 1:
        errors.append(f"{name}: требуется одно объявление числа строк")
    starts = []
    for number, line in visible:
        match = ENTRY_RE.fullmatch(line)
        if match:
            starts.append((number, match))
        elif line.startswith("## ") and "[" in line:
            errors.append(f"{name}:{number}: повреждённый заголовок адреса")
    for pos, (start, match) in enumerate(starts):
        stop = starts[pos + 1][0] if pos + 1 < len(starts) else len(lines) + 1
        address = f"{match[1]}[{match[2]}]"
        if match[1] != name:
            errors.append(f"{name}:{start}: чужой адрес {address}")
        markers = []
        for number, line in visible:
            if not start < number < stop:
                continue
            status, label = STATUS_RE.fullmatch(line), LABEL_RE.fullmatch(line)
            if status:
                markers.append((number, "Статус", status[1]))
            elif label:
                markers.append((number, label[1], None))
            elif line.startswith("**Статус"):
                errors.append(f"{address}:{number}: неверная форма статуса")
        counts = Counter(label for _, label, _ in markers)
        if markers and markers[-1][1] != "Статус":
            errors.append(f"{address}: статус должен завершать запись")
        for label in (*REQUIRED_FIELDS, "Статус"):
            if counts[label] != 1:
                errors.append(f"{address}: поле {label} должно встречаться ровно один раз, найдено {counts[label]}")
        for label in OPTIONAL_FIELDS:
            if counts[label] > 1:
                errors.append(f"{address}: дублирующееся поле {label}")
        fields, status_value = {}, None
        for mpos, (number, label, value) in enumerate(markers):
            after = markers[mpos + 1][0] if mpos + 1 < len(markers) else stop
            body = "\n".join(lines[number:after - 1]).strip("\n")
            if label == "Статус":
                status_value = value
                if value not in ALLOWED_STATUSES:
                    errors.append(f"{address}: неизвестный статус {value}")
                if body.strip():
                    errors.append(f"{address}: текст вне поля после статуса")
            elif label in (*REQUIRED_FIELDS, "EN-вариант"):
                fenced = re.fullmatch(r"~~~text\n(.*?)\n~~~\s*", body, re.DOTALL)
                if not fenced:
                    errors.append(f"{address}: поле {label} требует одного блока ~~~text")
                fields[label] = fenced[1] if fenced else body
            else:
                if label not in OPTIONAL_FIELDS:
                    errors.append(f"{address}: неизвестное поле {label}")
                fields[label] = body.strip()
        if "EN-вариант" in fields and fields.get("Причина", "").strip() in {"", "—"}:
            errors.append(f"{address}: EN-вариант без причины")
        if "Причина" in fields and "EN-вариант" not in fields:
            errors.append(f"{address}: причина EN-варианта без самого варианта")
        entries.append({"index": int(match[2]), "fields": fields, "status": status_value})
    if [e["index"] for e in entries] != list(range(len(entries))):
        errors.append(f"{name}: нарушен порядок или уникальность адресов")
    if len(declared) == 1 and int(declared[0]) != len(entries):
        errors.append(f"{name}: объявлено {declared[0]} строк, найдено {len(entries)}")
    return entries, errors


def read_index(text, errors):
    result = {}
    for number, line in visible_lines(text, "MESSAGE-INDEX.md", errors):
        if not line.startswith("| ["):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        match = re.fullmatch(r"\[([a-z0-9_]+)\]\(messages/([a-z0-9_]+)\.md\)", cells[0])
        if not match or len(cells) < 2 or not cells[1].isdigit():
            errors.append(f"MESSAGE-INDEX.md:{number}: неверная строка индекса")
            continue
        name, target = match.groups()
        if name != target or name in result:
            errors.append(f"MESSAGE-INDEX.md:{number}: повтор или несовпадение имени с целью")
        result[name] = int(cells[1])
    return result


def markdown_files(root):
    files = [p for p in (root / "README.md", root / "AGENTS.md", root / "archive/README.md") if p.is_file()]
    for folder in ("translation", "context", "tools"):
        if (root / folder).exists():
            files.extend(p for p in (root / folder).rglob("*.md") if ".git" not in p.parts and not p.is_symlink())
    return sorted(set(files))


def anchors(text):
    result, repetitions = set(), Counter()
    for _, line in visible_lines(text, "anchors", []):
        result.update(re.findall(r'<a\s+(?:id|name)=["\x27]([^"\x27]+)["\x27]\s*>\s*</a>', line))
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            slug = re.sub(r"[^\w\- ]", "", re.sub(r"<[^>]*>", "", match[1]).lower()).replace(" ", "-")
            repeat = repetitions[slug]
            repetitions[slug] += 1
            result.add(f"{slug}-{repeat}" if repeat else slug)
    return result


def validate_links(root, documents, errors):
    cache = {}
    for path, text in documents.items():
        visible = "\n".join(line for _, line in visible_lines(text, str(path.relative_to(root)), errors))
        explicit = re.findall(r'<a\s+(?:id|name)=["\x27]([^"\x27]+)["\x27]\s*>\s*</a>', visible)
        if len(explicit) != len(set(explicit)):
            errors.append(f"{path.relative_to(root)}: повтор явного якоря")
        for match in LINK_RE.finditer(visible):
            link = match[1].strip("<>")
            if re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I):
                continue
            part, separator, fragment = unquote(link).partition("#")
            target = (path.parent / part).resolve() if part else path.resolve()
            if not target.exists():
                errors.append(f"{path.relative_to(root)}: не найдена ссылка {link}")
            elif separator and fragment and target.suffix.lower() == ".md":
                if target not in cache:
                    cache[target] = anchors(target.read_text(encoding="utf-8-sig"))
                if fragment not in cache[target]:
                    errors.append(f"{path.relative_to(root)}: не найден якорь {link}")


def validate_coverage(text, expected, errors):
    spans, empty, count_rows = {name: [] for name in expected}, Counter(), 0
    for number, line in visible_lines(text, "COVERAGE.md", errors):
        if not re.match(r"^\|\s*\x60?[a-z0-9_]+\x60?\s*\|", line):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if len(cells) != 5:
            errors.append(f"COVERAGE.md:{number}: требуется пять колонок")
            continue
        name, span, context, topic, notes = cells
        name, span = name.strip("\x60"), span.strip("\x60")
        count_rows += 1
        if name not in expected:
            errors.append(f"COVERAGE.md:{number}: неизвестный MES {name}")
            continue
        if not LINK_RE.fullmatch(context) or "#" not in context:
            errors.append(f"COVERAGE.md:{number}: нужна ссылка на конкретный раздел")
        if not topic or not notes or topic in {"общий ресурс", "контекст", "—"}:
            errors.append(f"COVERAGE.md:{number}: отсутствует назначение или основание")
        if span == "—":
            empty[name] += 1
            if expected[name] != 0:
                errors.append(f"COVERAGE.md:{number}: непустой MES отмечен пустым")
            continue
        match = re.fullmatch(r"(\d{4})(?:[–-](\d{4}))?", span)
        if not match:
            errors.append(f"COVERAGE.md:{number}: неверный диапазон {span}")
            continue
        start, end = int(match[1]), int(match[2] or match[1])
        if start > end or end >= expected[name]:
            errors.append(f"COVERAGE.md:{number}: диапазон за границами {name}: {span}")
        else:
            spans[name].append((start, end))
    for name, count in expected.items():
        if count == 0:
            if empty[name] != 1 or spans[name]:
                errors.append(f"COVERAGE.md: нужен один явный пустой диапазон {name}")
            continue
        cursor = 0
        for start, end in sorted(spans[name]):
            if start != cursor:
                errors.append(f"COVERAGE.md: разрыв или перекрытие {name}, ожидался {cursor:04d}, найден {start:04d}")
            cursor = max(cursor, end + 1)
        if cursor != count:
            errors.append(f"COVERAGE.md: покрытие {name} заканчивается на {cursor}, ожидалось {count}")
    return count_rows


def validate(root, *, expected_files=74, expected_addresses=3123, expected_chapters=13):
    errors = []
    stats = dict(files=0, addresses=0, en_variants=0, coverage_ranges=0, statuses=Counter())
    corpus, index = root / "translation", root / "translation/MESSAGE-INDEX.md"
    if not index.is_file():
        return ["Нет translation/MESSAGE-INDEX.md"], stats
    expected = read_index(index.read_text(encoding="utf-8-sig"), errors)
    files = sorted((corpus / "messages").glob("*.md"))
    stats["files"] = len(files)
    if len(expected) != expected_files or len(files) != expected_files:
        errors.append(f"MES: ожидалось {expected_files}, файлов {len(files)}, в индексе {len(expected)}")
    if sum(expected.values()) != expected_addresses:
        errors.append(f"Индекс: ожидалось {expected_addresses} адресов, найдено {sum(expected.values())}")
    names = {p.stem for p in files}
    if names != set(expected):
        errors.append(f"Состав MES не совпадает с индексом: {sorted(names ^ set(expected))}")
    for path in files:
        entries, local_errors = parse_message(path.read_text(encoding="utf-8-sig"), path.stem)
        errors.extend(local_errors)
        stats["addresses"] += len(entries)
        if len(entries) != expected.get(path.stem):
            errors.append(f"{path.name}: ожидалось {expected.get(path.stem)} адресов по индексу, найдено {len(entries)}")
        stats["statuses"].update(e["status"] for e in entries if e["status"])
        stats["en_variants"] += sum("EN-вариант" in e["fields"] for e in entries)
    if stats["addresses"] != expected_addresses:
        errors.append(f"Адресов: ожидалось {expected_addresses}, найдено {stats['addresses']}")
    chapters = sorted((corpus / "context/STORY").glob("[0-9][0-9]-*.md"))
    if [p.name[:2] for p in chapters] != [f"{i:02d}" for i in range(1, expected_chapters + 1)]:
        errors.append(f"Глав STORY: требуется последовательность 01–{expected_chapters:02d}")
    coverage = corpus / "context/COVERAGE.md"
    if coverage.is_file():
        stats["coverage_ranges"] = validate_coverage(coverage.read_text(encoding="utf-8-sig"), expected, errors)
    else:
        errors.append("Нет постоянной карты translation/context/COVERAGE.md")
    for forbidden in ("units", "entities", "reports", "cache", "dossiers"):
        if (corpus / forbidden).exists():
            errors.append(f"В активном корпусе промежуточный слой translation/{forbidden}")
    validate_links(root, {p: p.read_text(encoding="utf-8-sig") for p in markdown_files(root)}, errors)
    return errors, stats


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        errors, stats = validate(ROOT)
    except (OSError, UnicodeError) as error:
        print(f"CHECK FAILED\n- Ошибка чтения: {error}")
        return 1
    if errors:
        print("CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("CHECK OK " + " ".join(f"{key}={stats[key]}" for key in ("files", "addresses", "en_variants", "coverage_ranges")))
    print("STATUSES " + ", ".join(f"{name}={count}" for name, count in sorted(stats["statuses"].items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
