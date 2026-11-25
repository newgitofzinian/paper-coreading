"""List figure/table caption candidates and possible discussion pages in a PDF."""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

# Keep Roman numerals case-sensitive so that words such as "in" cannot be IDs.
IDENTIFIER = r"(?:[A-Z]?\d+(?:[.-]\d+)*[a-z]?|[IVXLCDM]+)(?![A-Za-z0-9])"
LABEL = re.compile(
    rf"(?P<label>(?<![A-Za-z])(?i:fig(?:ure)?s?\.?|tables?)|图|表)\s*"
    rf"(?P<number>{IDENTIFIER})"
)
MORE_IDS = re.compile(rf"\s*(?:,\s*(?:and\s+)?|and\s+|、|和)\s*({IDENTIFIER})")
BODY_START = re.compile(
    r"^(?:shows?\b|illustrates?\b|provides?\b|presents?\b|depicts?\b|"
    r"summarizes?\b|lists?\b|is\b|are\b|as\b|所示|显示|展示|给出|表示|中|为|及|和|的)",
    re.IGNORECASE,
)


def key(label, number):
    kind = "表" if label.lower().startswith("tab") or label == "表" else "图"
    return kind, number


def caption_preview(lines, line_number, match):
    line = lines[line_number]
    if match.start() or match["label"].rstrip(".").lower().endswith("s"):
        return None
    tail = line[match.end():]
    title = tail.lstrip(" \t.:：．。—–-")
    if not title:
        if line_number + 1 < len(lines) and not LABEL.match(lines[line_number + 1]):
            return lines[line_number + 1][:180]
        return "（标题待核）"
    if BODY_START.match(title) or tail[0] in "(（,，、)）":
        return None
    # A floating caption can interrupt a sentence immediately before its citation.
    if line_number:
        previous = LABEL.match(lines[line_number - 1])
        if previous and key(*previous.groups()) == key(*match.groups()):
            return None
        next_label = LABEL.match(lines[line_number + 1]) if line_number + 1 < len(lines) else None
        cited_next = next_label and key(*next_label.groups()) == key(*match.groups())
        if not cited_next and re.search(r"(?:\b(?:in|see|from)|如|见)\s*$", lines[line_number - 1], re.I):
            return None
    if tail == title and match["label"] not in ("图", "表"):
        return None
    return title[:180]


def scan(document):
    captions = []
    mentions = defaultdict(set)
    empty = []
    for page_index in range(len(document)):
        page_number = page_index + 1
        page = document[page_index]
        try:
            text_page = page.get_textpage()
            try:
                content = text_page.get_text_bounded().replace("\x02", "-")
            finally:
                text_page.close()
        finally:
            page.close()
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        if not lines:
            empty.append(page_number)
        for i, line in enumerate(lines):
            for match in LABEL.finditer(line):
                item = key(match["label"], match["number"])
                preview = caption_preview(lines, i, match)
                if preview is not None:
                    captions.append((item, page_number, preview))
                    continue
                mentions[item].add(page_number)
                end = match.end()
                while extra := MORE_IDS.match(line, end):
                    mentions[key(match["label"], extra[1])].add(page_number)
                    end = extra.end()
    return captions, mentions, empty


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    try:
        import pypdfium2
    except ImportError:
        parser.exit(2, "当前 Python 缺少 pypdfium2，请使用含该包的解释器。\n")
    try:
        doc = pypdfium2.PdfDocument(args.pdf)
        try:
            captions, mentions, empty = scan(doc)
        finally:
            doc.close()
    except (OSError, ValueError, pypdfium2.PdfiumError) as error:
        parser.exit(1, f"无法读取 PDF：{error}\n")
    print("编号\tPDF 页\t图表标题候选（节选）\t正文提及候选页")
    for item, page, preview in captions:
        refs = ", ".join(map(str, sorted(mentions[item]))) or "待定位"
        print(f"{item[0]} {item[1]}\t{page}\t{preview}\t{refs}")
    if not captions:
        print("未识别到图表标题候选，请查看原页。", file=sys.stderr)
    if empty:
        print("缺少可提取文本的 PDF 页：" + ", ".join(map(str, empty)), file=sys.stderr)


if __name__ == "__main__":
    main()
