"""Exercise file:// in an isolated browser profile. No running server or live site."""

import csv
import io
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
APP = (ROOT / "index.html").as_uri()
STORAGE = "hoa-pho-tu-tien.1"


def animation():
    """Two synthetic 1x1 pixels, red for 100 ms and blue for 250 ms."""

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    def control(sequence, ms):
        return chunk(b"fcTL", struct.pack(">IIIIIHHBB", sequence, 1, 1, 0, 0, ms, 1000, 0, 0))

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
        + chunk(b"acTL", struct.pack(">II", 2, 0))
        + control(0, 100)
        + chunk(b"IDAT", zlib.compress(b"\x00\xff\x00\x00\xff"))
        + control(1, 250)
        + chunk(b"fdAT", struct.pack(">I", 2) + zlib.compress(b"\x00\x00\x00\xff\xff"))
        + chunk(b"IEND", b"")
    )


class Offline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        channel = os.getenv("BROWSER_CHANNEL")
        cls.browser = (
            driver.firefox.launch()
            if channel == "firefox"
            else driver.chromium.launch(channel=channel or None)
        )
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.context = self.browser.new_context(offline=True, viewport={"width": 1366, "height": 850})
        self.addCleanup(self.context.close)
        self.context.set_default_timeout(12000)
        expect.set_options(timeout=10000)
        self.errors = []
        self.context.on("page", lambda page: page.on("pageerror", lambda e: self.errors.append(str(e))))
        self.context.on(
            "request", lambda r: self.errors.append(r.url) if r.url.startswith(("http:", "https:")) else None
        )
        self.page = self.context.new_page()

    def tearDown(self):
        self.assertEqual(self.errors, [])

    def download(self, locator):
        with self.page.expect_download() as pending:
            locator.click()
        return pending.value.path().read_bytes()

    def storage(self):
        return self.page.evaluate("key => JSON.parse(localStorage.getItem(key))", STORAGE)

    def preview(self, contents):
        self.page.locator("#importFile").set_input_files(
            {"name": "ghi-chu.json", "mimeType": "application/json", "buffer": contents}
        )
        expect(self.page.locator("#pop[open]")).to_be_visible()

    def test_standalone(self):
        page = self.page
        page.goto(APP + "#khung")
        html = self.download(page.locator('[data-do="savePlayer"]'))
        script = self.download(page.locator('[data-do="saveScript"]'))
        for content in [html, script]:
            self.assertIn((ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n").strip(), content)
            for marker in [b'id="library"', b"phoDong", b"Khung-hinh.js", b"base64,", b"P001", b"99scw.cn"]:
                self.assertNotIn(marker, content)
        self.assertIn(script, html)
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(
                [sys.executable, "-B", ROOT / "tools/export_player.py", folder],
                check=True,
                capture_output=True,
            )
            standalone = Path(folder, "hoa-pho-player.html")
            self.assertEqual(standalone.read_bytes(), html)
            self.assertEqual(Path(folder, "hoa-pho-player.js").read_bytes(), script)
            page.goto(standalone.as_uri())
            player = page.locator("hoa-pho-player")
            player.locator('input[type="file"]').set_input_files(
                {"name": "mẫu & <b>.png", "mimeType": "image/png", "buffer": animation()}
            )
            expect(player.locator("#position")).to_have_text("1 / 2")
            self.assertFalse(player.evaluate("el => el.playing"))
            pixel = (
                "el => [...el.shadowRoot.querySelector('canvas').getContext('2d').getImageData(0,0,1,1).data]"
            )
            self.assertEqual(player.evaluate(pixel), [255, 0, 0, 255])
            player.locator("#next").click()
            expect(player.locator("#position")).to_have_text("2 / 2")
            expect(player.locator("#scrub")).to_have_attribute("aria-valuetext", "2 / 2")
            self.assertEqual(player.evaluate(pixel), [0, 0, 255, 255])
            png = self.download(player.locator("#snapshot"))
            self.assertTrue(png.startswith(b"\x89PNG\r\n"))
            saved_pixel = page.evaluate(
                """async bytes => {
                const frame = await createImageBitmap(new Blob([new Uint8Array(bytes)], {type:'image/png'}));
                const context = new OffscreenCanvas(1, 1).getContext('2d');
                context.drawImage(frame, 0, 0);
                frame.close();
                return [...context.getImageData(0, 0, 1, 1).data];
            }""",
                list(png),
            )
            self.assertEqual(saved_pixel, [0, 0, 255, 255])
            timing = self.download(player.locator("#timing"))
            self.assertEqual(
                timing.decode().splitlines(),
                ["frame,start_ms,duration_ms,width_px,height_px", "1,0,100,1,1", "2,100,250,1,1"],
            )
            player.locator("#language").click()
            expect(player.locator("#open")).to_have_text("Open image")
            expect(player.locator("#filename")).to_have_text("mẫu & <b>.png")
            player.locator("#next").click()
            expect(player.locator("#position")).to_have_text("1 / 2")
            player.locator('input[type="file"]').set_input_files(
                {"name": "broken.gif", "mimeType": "image/gif", "buffer": b"GIF89a"}
            )
            expect(player.locator('[role="alert"]')).to_be_visible()
            expect(player.locator("#snapshot")).to_be_disabled()

    def test_component_as_external_script(self):
        page = self.page
        page.goto(APP + "#khung")
        script = self.download(page.locator('[data-do="saveScript"]'))
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "viewer.js").write_bytes(script)
            host = Path(folder, "host.html")
            host.write_text(
                '<!doctype html><html lang="en"><script src="viewer.js"></script>'
                '<div style="width:310px"><hoa-pho-player local></hoa-pho-player></div>'
                "<hoa-pho-player></hoa-pho-player></html>",
                encoding="utf-8",
            )
            page.goto(host.as_uri())
            players = page.locator("hoa-pho-player")
            player = players.first
            (webp,) = ROOT.glob("03-*/*/T114-*.webp")
            player.locator('input[type="file"]').set_input_files(webp)
            expect(player.locator("#position")).to_have_text("1 / 8")
            self.assertTrue(player.locator("#transport").evaluate("el => el.scrollWidth <= el.clientWidth"))
            self.assertEqual(players.last.evaluate("el => el.frameCount"), 0)
            player.locator("#screen").press("ArrowLeft")
            expect(player.locator("#position")).to_have_text("8 / 8")
            self.assertTrue(player.evaluate("el => el.step(-17)"))
            expect(player.locator("#position")).to_have_text("7 / 8")
            # A decode started just before pause must not move a paused playhead.
            result = player.evaluate("""async el => {
                el.play(); el.pause();
                await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
                return [el.frameIndex, el.playing];
            }""")
            self.assertEqual(result, [6, False])
            player.evaluate("el => el.play()")
            page.wait_for_function("document.querySelector('hoa-pho-player').frameIndex !== 6")
            self.assertTrue(player.evaluate("el => { el.remove(); return !el.playing && !el.frameCount; }"))

    def test_player_api_with_untyped_bytes(self):
        page = self.page
        page.goto(APP + "#khung")
        viewer = page.locator("hoa-pho-player")
        # Blob([bytes]) has no name or MIME type in an editor or a worker.
        result = viewer.evaluate(
            """async (el, data) => {
                const bytes = new Blob([new Uint8Array(data)]);
                if (!await el.load(bytes, {frame:1, label:'Overlay'})) return 'load failed';
                const opened = el.frameIndex;
                const renders = await Promise.all([el.seek(0), el.seek(1), el.seek(0)]);
                let problem;
                try { await el.seek(el.frameCount); }
                catch (error) { problem = error.name; }
                return [opened, renders, el.frameIndex, problem, el.playing];
            }""",
            list(animation()),
        )
        self.assertEqual(result, [1, [False, False, True], 0, "RangeError", False])
        expect(viewer.locator("#filename")).to_have_text("Overlay")
        expect(viewer.locator("canvas")).to_have_accessible_name("Overlay")
        expect(viewer.locator("#position")).to_have_text("1 / 2")
        self.assertTrue(
            viewer.evaluate("(el, data) => el.load(new Blob([new Uint8Array(data)]))", list(animation()))
        )
        expect(viewer.locator("canvas")).to_have_accessible_name("Khung hình 1 / 2")
        viewer.locator("#language").click()
        viewer.locator("#next").click()
        expect(viewer.locator("canvas")).to_have_accessible_name("Frame 2 / 2")
        # Clearing the source while a new one is loading must cancel both.
        self.assertEqual(
            viewer.evaluate(
                """async (el, data) => {
                    const opened = el.load(new Blob([new Uint8Array(data)], {type:'image/apng'}));
                    el.close();
                    return [await opened, el.frameCount, el.playing];
                }""",
                list(animation()),
            ),
            [False, 0, False],
        )
        expect(viewer.locator("#snapshot")).to_be_disabled()
        expect(viewer.locator("#error")).to_be_hidden()

    def test_detail_and_comparison(self):
        page = self.page
        page.goto(APP + "#H001")
        view = page.locator("#motion")
        expect(view.locator("#position")).to_have_text("10 / 16")
        self.assertFalse(view.evaluate("el => el.playing"))
        page.keyboard.press("Shift+ArrowRight")
        expect(view.locator("#position")).to_have_text("11 / 16")
        view.locator("#rate").select_option("0.5")
        view.locator('[data-zoom="2"]').click()
        expect(view.locator('[data-zoom="2"]')).to_have_attribute("aria-pressed", "true")
        page.locator('#pop [data-do="version"][data-v="1"]').click()
        expect(view).to_have_count(0)
        expect(page.locator("#pop img.full")).to_be_visible()
        page.keyboard.press("Escape")
        for code in ["H001", "H002"]:
            page.locator("#c" + code + " .pin").click()
        page.locator('#dock [data-do="compare"]').click()
        expect(page.locator(".panel hoa-pho-player #play:enabled")).to_have_count(2)
        players = page.locator(".panel hoa-pho-player")
        self.assertEqual(players.evaluate_all("els => els.map(el => el.playing)"), [False, False])
        players.first.locator("#play").click()
        self.assertEqual(players.evaluate_all("els => els.map(el => el.playing)"), [True, False])
        page.keyboard.press("Escape")
        expect(page.locator("#pop")).to_be_hidden()
        for i in range(2):
            expect(players.nth(i)).to_have_js_property("frameCount", 0)

    def test_no_decoder_fallback(self):
        page = self.page
        page.add_init_script("Object.defineProperty(window, 'ImageDecoder', {value: undefined})")
        page.goto(APP + "#H001")
        expect(page.locator("#motion [role=alert]")).to_contain_text("Chrome")
        expect(page.locator("#pop .controls a")).to_have_attribute(
            "href", "06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H001-bay-hu-anh-phap-than-01-bang-dong.gif"
        )
        expect(page.locator('#pop img[src$=".gif"]')).to_have_count(0)
        page.keyboard.press("Escape")
        expect(page.locator("#cH001 canvas.ready")).to_be_visible()

    def test_missing_companion_file(self):
        page = self.page
        with tempfile.TemporaryDirectory() as folder:
            slim = Path(folder, "index.html")
            slim.write_bytes((ROOT / "index.html").read_bytes())
            page.goto(slim.as_uri() + "#khung")
            expect(page.locator("hoa-pho-player #open")).to_be_visible()
            page.goto(slim.as_uri() + "#M")
            expect(page.locator("#missingMedia")).to_be_visible()
            page.goto(slim.as_uri() + "#H001")
            expect(page.locator("#pop [role=alert]")).to_contain_text("Khung-hinh.js")
            expect(page.locator('#pop img[src$=".gif"]')).to_have_count(0)
            page.keyboard.press("Escape")
            Path(folder, "Khung-hinh.js").write_bytes((ROOT / "Khung-hinh.js").read_bytes())
            page.locator("#cH001 .art").click()
            expect(page.locator("#motion #play")).to_be_enabled()

    def test_all_catalog_images_decode(self):
        page = self.page
        page.goto(APP + "#khung")
        totals = page.evaluate("""async () => {
            const {items, refs} = JSON.parse(document.getElementById('library').textContent);
            const queue = items.flatMap(x => x.views).concat(refs.map(path => ({path})));
            const size = queue.length;
            let decoded = 0;
            async function worker() {
                const img = new Image();
                while (queue.length) {
                    const view = queue.pop();
                    try {
                        // Wait for the new resource before reading dimensions on a reused image.
                        await new Promise((resolve, reject) => {
                            img.onload = resolve;
                            img.onerror = reject;
                            img.src = view.path;
                        });
                        await img.decode();
                    }
                    catch { throw new Error('Cannot decode ' + view.path); }
                    const [w, h] = view.focus || view.hand || [view.w, view.h];
                    if (!img.naturalWidth || (w && (img.naturalWidth !== w || img.naturalHeight !== h))) {
                        throw new Error('Unexpected dimensions for ' + view.path);
                    }
                    decoded++;
                }
            }
            await Promise.all([worker(), worker(), worker()]);
            return [decoded, size];
        }""")
        self.assertEqual(totals[0], totals[1])
        self.assertGreater(totals[0], 0)

    def test_source_shown_for_every_view(self):
        # Match the rendered title, attribution and displayed file, including alternative angles.
        page = self.page
        page.goto(APP + "#P")
        totals = page.evaluate("""async () => {
            const {items} = JSON.parse(document.getElementById('library').textContent);
            let checked = 0;
            for (const item of items) {
                for (const [index, view] of item.views.entries()) {
                    showDetail(item.id, index);
                    const dialog = document.querySelector('dialog[open]');
                    const link = dialog.querySelector('aside .viewlinks a');
                    const media = view.key
                        ? dialog.querySelector('hoa-pho-player')?.dataset.clip === view.key
                        : [...dialog.querySelectorAll('.stage img')].some(n => n.getAttribute('src') === view.path);
                    if (!media || link?.getAttribute('href') !== view.src ||
                        link.textContent.trim() !== view.title.trim() ||
                        dialog.querySelector('aside .code')?.textContent !== item.id ||
                        dialog.querySelector('aside h2')?.textContent !== item.name) {
                        throw new Error('Wrong source or media for ' + item.id + ' at ' + view.path);
                    }
                    if (++checked % 25 === 0) await new Promise(requestAnimationFrame);
                }
            }
            return [checked, items.reduce((n,item) => n + item.views.length, 0)];
        }""")
        self.assertGreater(totals[0], 0)
        self.assertEqual(totals[0], totals[1])

    def test_all_controlled_frames(self):
        page = self.page
        page.goto(APP + "#H001")
        player = page.locator("#motion")
        expect(player.locator("#play")).to_be_enabled()
        decoded = player.evaluate("""async player => {
            const {items} = JSON.parse(document.getElementById('library').textContent);
            const clips = items.flatMap(item => item.views).filter(v => v.key);
            let frames = 0, current;
            player.addEventListener('framechange', event => { current = event.detail; });
            for (const v of clips) {
                const ok = await player.load(await clipBlob(v));
                if (!ok || player.playing || player.frameCount !== v.n) throw new Error(v.key);
                let durationUs = 0;
                for (let i = 0; i < v.n; i++) {
                    if (i && !await player.seek(i)) throw new Error('Failed to seek ' + v.key);
                    if (current.index !== i || current.count !== v.n || !current.width || !current.height) {
                        throw new Error('Bad frame ' + v.key + ' at ' + i);
                    }
                    durationUs += current.durationUs;
                    frames++;
                }
                if (v.ms && durationUs !== v.ms * 1000) throw new Error('Bad duration ' + v.key);
            }
            player.close();
            return [clips.length, frames];
        }""")
        self.assertGreater(decoded[0], 0)
        self.assertGreater(decoded[1], decoded[0])

    def test_mobile_layout(self):
        page = self.page
        page.set_viewport_size({"width": 360, "height": 800})
        page.goto(APP + "#khung")
        expect(page.locator("hoa-pho-player #open")).to_be_visible()
        self.assertTrue(page.locator("#pop").evaluate("el => el.scrollWidth <= el.clientWidth"))
        page.keyboard.press("Escape")
        page.locator('#tabs [data-v="F"]').click()
        expect(page.locator('[data-do="import"]')).to_be_visible()
        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_notes_across_windows(self):
        page = self.page
        page.goto(APP + "#P001")
        second = self.context.new_page()
        second.goto(APP + "#P002")
        page.bring_to_front()
        page.locator("#memo").click()
        page.locator("#memo").fill("Hành trình 🐈")
        expect(page.locator("#memo")).to_have_value("Hành trình 🐈")
        expect(page.locator("#status")).to_contain_text("Đã lưu trong trình duyệt")
        second.bring_to_front()
        second.locator('#pop [data-do="fav"]').click()
        value = second.evaluate("key => JSON.parse(localStorage.getItem(key))", STORAGE)
        self.assertEqual(value["favs"], ["P002"])
        self.assertEqual(value["memos"], {"P001": "Hành trình 🐈"})

    def test_quota_and_conflicting_edit(self):
        page = self.page
        page.goto(APP + "#P001")
        second = self.context.new_page()
        second.goto(APP + "#P001")
        page.bring_to_front()
        page.evaluate("""() => {
            const original = Storage.prototype.setItem;
            window.noSpace = true;
            Storage.prototype.setItem = function(key, value) {
                if (window.noSpace) throw new DOMException('Full', 'QuotaExceededError');
                return original.call(this, key, value);
            };
        }""")
        page.locator("#memo").click()
        page.locator("#memo").fill("Bản tạm")
        expect(page.locator("#status")).to_contain_text("Chỉ lưu tạm")
        second.bring_to_front()
        second.locator("#memo").click()
        second.locator("#memo").fill("Bản đã lưu")
        expect(second.locator("#status")).to_contain_text("Đã lưu trong trình duyệt")
        page.bring_to_front()
        expect(page.locator("#otherNote")).to_have_text("Bản đã lưu")
        page.evaluate("window.noSpace = false")
        page.locator("#pop .fav").click()
        self.assertEqual(self.storage()["memos"]["P001"], "Bản đã lưu")
        page.locator("#useDraftNote").click()
        self.assertEqual(self.storage()["memos"]["P001"], "Bản tạm")
        expect(page.locator("#resolveNote")).to_be_hidden()

    def test_backup_round_trip_and_merge(self):
        page = self.page
        text = '\nGhi chú 🦋\n渡口 & "lời thoại" </textarea><b>không phải HTML</b>'
        page.goto(APP + "#P001")
        page.locator("#memo").fill(text)
        page.locator("#pop .fav").click()
        page.goto(APP + "#F")
        raw = self.download(page.locator('[data-do="backup"]'))
        data = json.loads(raw)
        self.assertEqual(
            data,
            {
                "format": "hoa-pho/saved",
                "version": 1,
                "items": [{"id": "P001", "favorite": True, "note": text}],
            },
        )
        self.assertIn("[P001]", self.download(page.locator('[data-do="export"]')).decode("utf-8-sig"))
        page.evaluate("key => localStorage.removeItem(key)", STORAGE)
        page.reload()
        self.preview(raw)
        self.assertIsNone(self.storage())
        page.keyboard.press("Escape")
        expect(page.locator("#pop")).to_be_hidden()
        self.assertIsNone(self.storage())
        self.preview(raw)
        page.locator('[data-do="merge"]').click()
        page.reload()
        page.locator("#cP001 .art").click()
        expect(page.locator("#memo")).to_have_value(text)
        expect(page.locator("#pop .fav")).to_have_attribute("aria-pressed", "true")
        page.keyboard.press("Escape")
        self.preview(raw)
        expect(page.locator('[data-do="merge"]')).to_be_disabled()
        page.keyboard.press("Escape")
        data["items"][0]["note"] = "Không ghi đè"
        data["items"] += [
            {"id": "U518", "favorite": True, "note": ""},
            {"id": "D001", "favorite": False, "note": "Thợ rèn"},
        ]
        self.preview(json.dumps(data).encode())
        expect(page.locator("#pop")).to_contain_text("U518")
        expect(page.locator("#pop")).to_contain_text("Giữ ghi chú hiện tại")
        page.locator('[data-do="merge"]').click()
        self.assertEqual(self.storage(), {"favs": ["P001"], "memos": {"P001": text, "D001": "Thợ rèn"}})

    def test_lost_storage_access_keeps_draft(self):
        page = self.page
        page.goto(APP + "#P001")
        # Another tab wrote to the same key while this editor was open.
        page.evaluate(
            "key => localStorage.setItem(key, JSON.stringify({favs:[], memos:{P001:'Từ máy'}}))", STORAGE
        )
        page.locator("#memo").fill("Bản nháp")
        expect(page.locator("#otherNote")).to_have_text("Từ máy")
        page.evaluate("""() => {
            window.savedRead = Storage.prototype.getItem;
            Storage.prototype.getItem = () => { throw new DOMException('Blocked', 'SecurityError'); };
        }""")
        page.locator("#useSavedNote").click()
        expect(page.locator("#status")).to_contain_text("Chưa đọc được")
        expect(page.locator("#memo")).to_have_value("Bản nháp")
        page.evaluate("() => { Storage.prototype.getItem = window.savedRead; }")
        page.keyboard.press("Escape")
        page.goto(APP + "#F")
        backup = json.loads(self.download(page.locator('[data-do="backup"]')))
        self.assertEqual(backup["items"][0]["note"], "Bản nháp")
        page.locator("#cP001 .art").click()
        expect(page.locator("#resolveNote")).to_be_visible()
        page.locator("#useSavedNote").click()
        expect(page.locator("#memo")).to_have_value("Từ máy")
        expect(page.locator("#resolveNote")).to_be_hidden()
        self.assertEqual(self.storage()["memos"], {"P001": "Từ máy"})

    def test_edit_while_previewing_backup(self):
        page = self.page
        page.goto(APP + "#F")
        backup = {
            "format": "hoa-pho/saved",
            "version": 1,
            "items": [{"id": "P001", "favorite": True, "note": "Từ bản sao"}],
        }
        self.preview(json.dumps(backup).encode())
        second = self.context.new_page()
        second.goto(APP + "#P001")
        second.locator("#memo").fill("Đang viết")
        page.bring_to_front()
        page.locator('[data-do="merge"]').click()
        self.assertEqual(self.storage(), {"favs": ["P001"], "memos": {"P001": "Đang viết"}})

    def test_bad_backup_and_legacy_storage(self):
        page = self.page
        page.goto(APP + "#F")
        old = {"favs": ["D001"], "memos": {"P001": 42, "P002": "Giữ lại", "X999": "Dữ liệu cũ"}}
        page.evaluate("([key, value]) => localStorage.setItem(key, JSON.stringify(value))", [STORAGE, old])
        page.reload()
        expect(page.locator("#cP002")).to_be_visible()
        row = {"id": "P003", "favorite": True, "note": ""}
        for invalid in [
            b"{",
            b"{}",
            b'{"version":2,"format":"hoa-pho/saved","items":[]}',
            *[
                json.dumps({"format": "hoa-pho/saved", "version": 1, "items": [row, value]}).encode()
                for value in [
                    row,
                    dict(row, id="__proto__"),
                    dict(row, id="P004", note=3),
                    dict(row, id="P004", note="x" * 3001),
                ]
            ],
        ]:
            with self.subTest(payload=invalid[:100]):
                self.preview(invalid)
                expect(page.locator("#pop [role=alert]")).to_be_visible()
                expect(page.locator('#pop [data-do="merge"]')).to_have_count(0)
                page.keyboard.press("Escape")
                expect(page.locator("#pop")).to_be_hidden()
                self.assertEqual(self.storage(), old)
        page.locator("#cP002 .fav").click()
        self.assertEqual(self.storage()["memos"], old["memos"])

    def test_filter_detail_and_studio(self):
        page = self.page
        page.goto(APP)
        expect(page.locator(".composition")).to_have_count(24)
        search = page.locator("#search")
        for term in ["ben do duoi lieu", "江边渡口", "C001"]:
            search.fill(term)
            expect(page.locator("#cC001")).to_be_visible()
        page.locator("#cC001 .art").click()
        page.locator('#pop [data-do="version"][data-v="1"]').click()
        expect(page.locator("#pop .controls .active").first).to_have_text("Từ sông")
        page.keyboard.press("Escape")
        page.goto(APP + "#E002-15")
        expect(page.locator("#faceTitle")).to_contain_text("E002-15")
        page.locator('[data-do="replaceBeat"]').click()
        page.locator("#frameRate").select_option("24")
        raw = self.download(page.locator('[data-do="outStory"]'))
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
        self.assertEqual(rows[0]["Mã nét"], "E002-15")
        self.assertEqual(rows[0]["FPS"], "24")
        self.assertEqual(rows[0]["Từ khung"], "1")
        self.assertTrue(rows[0]["Nguồn nét"].startswith("https://"))
        page.evaluate(
            "() => { Storage.prototype.setItem = () => { throw new DOMException('Full', 'QuotaExceededError'); }; }"
        )
        page.locator('[data-do="addBeat"]').click()
        expect(page.locator("#shotNote")).to_contain_text("Chỉ lưu tạm")

    def test_large_group(self):
        page = self.page
        page.goto(APP + "#U")
        expect(page.locator("#count")).to_have_text("847 / 847 mẫu")
        self.assertLessEqual(page.locator("#grid .card").count(), 72)
        page.locator("#cU060 .art").click()
        page.keyboard.press("ArrowRight")
        expect(page.locator("#pop .meta .code")).to_have_text("U061")
        page.keyboard.press("Escape")
        page.locator("#moreCards").evaluate("el => el.scrollIntoView()")
        expect(page.locator("#cU061")).to_be_visible()
        page.locator('[data-do="showAll"]').click()
        expect(page.locator("#cU849")).to_be_visible()
        codes = page.locator("#grid .card").evaluate_all("els => els.map(e => e.id)")
        self.assertEqual(len(codes), 847)
        self.assertEqual(len(set(codes)), len(codes))
        self.assertEqual(codes[-1], "cU849")
        page.locator("#coTint").select_option(label="Vàng")
        page.locator("#search").fill("kim tam")
        expect(page.locator("#cU274")).to_be_visible()
        page.locator("#reset").click()
        page.locator("#search").fill("U849")
        expect(page.locator("#cU849")).to_be_visible()


if __name__ == "__main__":
    unittest.main()
