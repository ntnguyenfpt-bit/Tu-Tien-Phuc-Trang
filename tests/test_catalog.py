"""Offline consistency checks for the gallery, source tables and local media."""

import base64
import csv
import json
import posixpath
import re
import unittest
from collections import Counter
from functools import cache
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPRESSIONS = "09-Bieu-cam/"
INSECTS = "12-Co-trung-Co-Tien-Lo/"
EXPRESSION_PATH = "Tệp tính từ 09-Bieu-cam"


def read_table(filename, key):
    """Reject duplicate keys before joining tables to the embedded JSON."""
    rows = {}
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        for row in reader:
            location = f"{filename}:{reader.line_num}"
            if None in row or None in row.values() or not row.get(key):
                raise AssertionError(f"{location} malformed row or missing {key}")
            if row[key] in rows:
                raise AssertionError(f"{location} duplicate {key} {row[key]}")
            rows[row[key]] = row
    return rows


def unique_object(pairs):
    # A duplicate JSON key normally disappears before we can check the index.
    result = {}
    for key, value in pairs:
        if key in result:
            raise AssertionError(f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


@cache
def directory_names(folder):
    # Path.exists() alone would accept spelling errors on Windows.
    return {entry.name for entry in folder.iterdir()}


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        block = re.search(r"""<script\b[^>]*\bid=["']library["'][^>]*>(.*?)</script>""", html, re.DOTALL)
        if not block:
            raise AssertionError("index.html is missing script#library")
        cls.library = json.loads(block[1], object_pairs_hook=unique_object)
        cls.studio = cls.library["studio"]
        cls.items = cls.library["items"]
        cls.cards = {item["id"]: item for item in cls.items}
        cls.views = [(item, n, view) for item in cls.items for n, view in enumerate(item["views"], start=1)]
        cls.folders = [p for p in ROOT.iterdir() if re.match(r"^\d\d-", p.name) and p.is_dir()]
        cls.images = {
            p.relative_to(ROOT).as_posix(): p
            for folder in cls.folders
            for p in folder.rglob("*")
            if p.suffix.lower() in {".gif", ".webp", ".jpg", ".jpeg", ".png"}
            and "Xem-nhanh" not in p.relative_to(ROOT).parts
            and p.is_file()
            and not p.is_symlink()
        }

    def check_fields(self, row, expected):
        for field, value in expected.items():
            self.assertEqual(row[field], str(value), f"{field}: {row[field]!r} != {value!r}")

    def test_catalog_files_and_sources(self):
        rows = read_table("Nguon-anh.csv", "Tệp trong thư mục")
        paths = [view["path"] for _, _, view in self.views]
        self.assertCountEqual(rows, paths)
        self.assertCountEqual(self.images, paths + self.library["refs"])
        self.assertCountEqual(self.library["refs"], (p for p in self.images if p.startswith("00-")))
        for item, number, view in self.views:
            path = view["path"]
            with self.subTest(card=item["id"], path=path):
                self.assertTrue(PurePosixPath(path).name.startswith(item["id"] + "-"))
                self.assertGreater(self.images[path].stat().st_size, 0)
                source = urlsplit(view["src"])
                self.assertTrue(source.scheme == "https" and source.hostname, view["src"])
                self.assertTrue(view["title"].strip())
                description = item["desc"]
                if item["kind"] == "U":
                    description += " · " + item["hue"]
                self.check_fields(
                    rows[path],
                    {
                        "Mã": item["id"],
                        "Ảnh số": number,
                        "Tên gợi nhớ": item["name"],
                        "Nhóm": item["family"],
                        "Vai trò hoặc thuộc tính": item["role"],
                        "Chi tiết tham khảo": description,
                        "Tên gốc": view["title"],
                        "Trang nguồn": view["src"],
                        "Loại ảnh": "Động" if view["anim"] else "Tĩnh",
                    },
                )

    def test_cross_references(self):
        self.assertTrue(self.cards)
        self.assertCountEqual(self.cards, (item["id"] for item in self.items))
        for code, item in self.cards.items():
            with self.subTest(card=code):
                self.assertRegex(code, r"^[A-Z][0-9]{3}$")
                self.assertEqual(code[0], item["kind"])
                self.assertTrue(item["views"])
                if "peer" in item:
                    self.assertNotEqual(code, item["peer"])
                    self.assertTrue(item["peer"] in self.cards, item["peer"])
        for _, title, codes, _ in self.library["boards"]:
            with self.subTest(scene=title):
                ids = codes.split(" ")
                self.assertEqual(len(ids), 5)
                self.assertEqual(len(set(ids)), len(ids))
                self.assertTrue(ids[0].startswith("C"), codes)
                self.assertFalse(set(ids) - self.cards.keys())
        portraits = [p[0] for p in self.studio["portraits"]]
        self.assertCountEqual(portraits, self.studio["anchors"])
        self.assertFalse(set(portraits) - self.cards.keys())
        self.assertFalse(self.studio["contours"].keys() - set(portraits))

    def test_offline_frames(self):
        # Read JSON as data. Never execute scripts to validate a contribution.
        script = (ROOT / "Khung-hinh.js").read_text(encoding="utf-8")
        start = re.search(r"\bwindow\.phoDong\s*=\s*", script)
        self.assertIsNotNone(start, "Missing window.phoDong in Khung-hinh.js")
        decoder = json.JSONDecoder(object_pairs_hook=unique_object)
        clips, _ = decoder.raw_decode(script, start.end())
        self.assertCountEqual(clips, [v["key"] for _, _, v in self.views if "key" in v])
        for item, _, view in self.views:
            with self.subTest(card=item["id"], path=view["path"]):
                # Creature WebPs can play directly, without a frame controller.
                if "key" not in view:
                    self.assertTrue(not view["anim"] or item["kind"] == "T")
                    continue
                self.assertTrue(view["anim"])
                self.assertIs(type(view["n"]), int)
                self.assertGreater(view["n"], 1)
                self.assertIs(type(view["still"]), int)
                self.assertTrue(0 <= view["still"] < view["n"], view["still"])
                raw = base64.b64decode(clips[view["key"]], validate=True)
                self.assertTrue(
                    raw == self.images[view["path"]].read_bytes(),
                    f"Khung-hinh.js differs from file for {view['key']}",
                )

    def test_expression_views(self):
        rows = read_table(EXPRESSIONS + "Phan-loai.csv", EXPRESSION_PATH)
        views = [(x, n, v) for x, n, v in self.views if x["kind"] == "E"]
        self.assertCountEqual((EXPRESSIONS + path for path in rows), (v["path"] for _, _, v in views))
        for item, number, view in views:
            with self.subTest(card=item["id"], path=view["path"]):
                self.assertEqual(view["local"], view["path"])
                row = rows[view["path"].removeprefix(EXPRESSIONS)]
                self.check_fields(
                    row,
                    {
                        "Mã bảng": item["id"],
                        "Tên bảng": item["name"],
                        "Nhóm": item["family"],
                        "Thành phần": item["usage"],
                        "Lối vẽ": item["style"],
                        "Vai": item["role"],
                        "Lứa tuổi gợi ý": item["age"],
                        "Cảm xúc gợi ý của bảng": ", ".join(item["moods"]),
                        "Số nét đã đánh dấu": item["picks"] if number == 1 else 0,
                        "Góc mặt": view["angle"],
                        "Tên ảnh": view["label"],
                        "Nền ảnh": view["bg"],
                        "Rộng (px)": view["w"],
                        "Cao (px)": view["h"],
                        "Khung hình": view.get("n", 1),
                        "Thời lượng (ms)": view["ms"] or "",
                        "Đuôi ảnh": view["ext"].upper(),
                        "Ảnh xem trước": "Động" if view["anim"] else "Tĩnh",
                        "Tên gốc": view["title"],
                        "Trang": view["host"],
                        "Liên kết nguồn": view["src"],
                        "Định dạng tại nguồn": view["offered"],
                        "Gợi ý quan sát": item["desc"],
                        "Lưu ý sử dụng": self.studio["rights"][view["rights"]],
                    },
                )

    def test_expression_samples(self):
        rows = read_table(EXPRESSIONS + "Chi-tiet-net.csv", "Mã nét")
        samples = self.studio["samples"]
        self.assertCountEqual(rows, (s["id"] for s in samples))
        counts = Counter(s["base"] for s in samples)
        for code, card in self.cards.items():
            if card["kind"] == "E":
                self.assertEqual(card["picks"], counts[code], code)
        for sample in samples:
            with self.subTest(sample=sample["id"]):
                row = rows[sample["id"]]
                item = self.cards[sample["base"]]
                view = item["views"][0]
                self.assertEqual(sample["dim"], [view["w"], view["h"]])
                self.check_fields(
                    row,
                    {
                        "Mã bảng": item["id"],
                        "Tên nét": sample["name"],
                        "Cảm xúc": sample["mood"],
                        "Kiểu mắt": sample["eyeType"],
                        "Khẩu hình": sample["lipType"],
                        "Vai": item["role"],
                        "Lứa tuổi gợi ý": item["age"],
                        "Lối vẽ": item["style"],
                        "Nhóm": item["family"],
                        EXPRESSION_PATH: view["path"].removeprefix(EXPRESSIONS),
                        "Rộng ảnh (px)": view["w"],
                        "Cao ảnh (px)": view["h"],
                        "Liên kết nguồn": view["src"],
                        "Định dạng tại nguồn": view["offered"],
                        "Lưu ý sử dụng": self.studio["rights"][view["rights"]],
                    },
                )
                for key, label in (("box", "Mặt"), ("eyes", "Mắt và mày"), ("mouth", "Miệng")):
                    rect = [int(row[f"{label} {part} (px)"]) for part in ("X", "Y", "rộng", "cao")]
                    self.assertEqual(sample[key], rect, label)
                    x, y, w, h = rect
                    self.assertTrue(
                        0 <= x < x + w <= view["w"] and 0 <= y < y + h <= view["h"],
                        f"{label} outside {view['path']}: {rect}",
                    )

    def test_insect_index(self):
        rows = read_table(INSECTS + "Danh-muc.csv", "Mã")
        placeholders = {"U518": "Chỉ có chữ L", "U583": "Chỉ có chữ Q"}
        self.assertEqual(
            {code: r["Tình trạng"] for code, r in rows.items() if not r["Tên tệp"]}, placeholders
        )
        cards = {code: x for code, x in self.cards.items() if x["kind"] == "U"}
        self.assertCountEqual(cards, rows.keys() - placeholders.keys())
        for code, card in cards.items():
            with self.subTest(card=code):
                (view,) = card["views"]
                row = rows[code]
                self.assertEqual(INSECTS + row["Tên tệp"], view["path"])
                self.check_fields(
                    row,
                    {
                        "Tên trên wiki": card["name"],
                        "Tên chữ Hán trong chỉ mục": card["han"],
                        "Cấp chuyển": card["family"],
                        "Lưu phái": " · ".join(card["schools"]),
                        "Vai trò": ", ".join(card["uses"]),
                        "Dáng chính gợi ý": card["role"],
                        "Màu gợi ý": card["hue"],
                        "Tình trạng": "Có hình",
                        "Trang riêng": view["src"],
                    },
                )

    def test_local_documentation_links(self):
        readmes = list(ROOT.glob("*.md")) + list((ROOT / "docs").rglob("*.md"))
        for folder in self.folders:
            readmes.extend(folder.rglob("README*.md"))
        for readme in readmes:
            base = readme.parent.relative_to(ROOT).as_posix()
            for target in re.findall(r"\]\(([^\s()]+)\)", readme.read_text(encoding="utf-8")):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(file=readme.relative_to(ROOT), link=target):
                    path = posixpath.normpath(posixpath.join(base, unquote(url.path)))
                    folder = ROOT
                    for name in PurePosixPath(path).parts:
                        self.assertTrue(name in directory_names(folder), f"Missing {path}")
                        folder /= name


if __name__ == "__main__":
    unittest.main()
