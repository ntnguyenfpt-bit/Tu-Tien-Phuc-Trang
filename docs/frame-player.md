# Họa phổ frame viewer

Inspect a local GIF, animated WebP or APNG in a browser. Stop on a frame, save a full-size PNG, or export a timing sheet to check a loop in an animation pipeline. The viewer works offline without a server, package manager or gallery files.

[Hướng dẫn tiếng Việt](../README.md) · [Test instructions](../CONTRIBUTING.md)

## Get the viewer

| Starting point | Steps |
| --- | --- |
| Browser | Download [index.html](../index.html) with **Download raw file**. Open the local file with `#khung` at the end of its address, or click **Ảnh động riêng** in the gallery. Click **English** in the viewer. **Tải HTML độc lập** saves the standalone page. **Lấy mã JavaScript** saves the component. |
| Checkout | Run `python tools/export_player.py ../hoa-pho-player` from the repository root with Python 3.12. The exporter reads [index.html](../index.html) and [LICENSE](../LICENSE) as text. It refuses to overwrite either output. |

Open `hoa-pho-player.html` directly in desktop Chrome or Edge. Drop a file on the viewer or click **Open image**. Playback starts paused. Focus the canvas area and press **←** or **→** to step, or **Space** to play and pause. Zoom and the background switch only affect the preview. PNG export preserves the decoded frame size and transparency.

Both exports contain just the original player code and its copyright and MIT notice. No media, catalog records, file names or personal notes are bundled. Keep the notice when reusing the code. The [MIT license](../LICENSE) covers only original source code in `index.html` and `Khung-hinh.js`. Images, icons, data and third-party content are excluded, including bytes embedded in either file.

## Embed the component

Put `hoa-pho-player.js` next to a page containing the following markup. The `local` attribute enables the file picker, drop target, PNG and CSV exports, and a language switch.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Frame check</title>
<script src="./hoa-pho-player.js"></script>
<hoa-pho-player local style="--frame-height: 45vh"></hoa-pho-player>
</html>
```

For an existing asset editor, omit `local` and pass a browser `File` or `Blob` yourself. If you already have a byte buffer, `await viewer.load(new Blob([buffer]))` works without a file name or MIME type. This example shows the duration of the current frame. The API uses zero-based indexes. The slider and CSV use one-based frame numbers.

```html
<script src="./hoa-pho-player.js"></script>
<label>Choose animation <input type="file" accept=".gif,.webp,.png,.apng"></label>
<hoa-pho-player lang="en"></hoa-pho-player>
<output></output>
<script>
  const viewer = document.querySelector('hoa-pho-player')
  const output = document.querySelector('output')
  viewer.addEventListener('framechange', ({detail}) => {
    const {index, count, durationUs} = detail
    const duration = durationUs == null ? '' : ' · ' + (durationUs / 1000) + ' ms'
    output.textContent = (index + 1) + ' / ' + count + duration
  })
  viewer.addEventListener('playererror', event => {
    output.textContent = event.detail.message
  })
  document.querySelector('input').onchange = async event => {
    const file = event.target.files[0]
    if (file) await viewer.load(file, {frame: 0, label: file.name})
  }
</script>
```

| API | Behavior |
| --- | --- |
| `await viewer.load(blob, {frame, label})` | Omit the second argument to open on frame 0 using the file name, if available. Set `label` to give the image a descriptive accessible name. Returns `true` after rendering, `false` on failure or cancellation. Loading a new source closes the previous decoder. |
| `await viewer.seek(index)` | Pauses and renders one frame. Returns `true` when drawn and `false` if superseded, closed or unavailable. An out-of-range index rejects with `RangeError` when a source is loaded. |
| `viewer.step(offset)` | Moves by a signed integer and wraps at either end. |
| `viewer.play()`, `viewer.pause()`, `viewer.close()` | Controls playback or releases the source. Removing the element closes it. Hiding the document pauses playback. |
| `frameIndex`, `frameCount`, `playing` | Read-only state. A count of zero means no source is open. |
| `framechange` | The element emits `detail` with `index`, `count`, `width`, `height`, `durationUs`. Duration is in microseconds and may be null. |
| `playererror` | The element emits a localized `detail.message` if the source cannot be decoded. |

## Timing sheet and limits

**Timing CSV** inspects each frame in order and writes `frame,start_ms,duration_ms,width_px,height_px`. The values come from the browser decoder. Changing playback speed leaves the export unchanged. Missing durations and dependent start times are blank. The CSV contains no image bytes.

The player uses [WebCodecs ImageDecoder](https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder). Support depends on the browser, format and context. Use a local file, localhost or HTTPS. The component loads the compressed file into memory and releases each decoded frame after drawing. Large files can take time to inspect. Unsupported or corrupt files show an error. The standalone page blocks network requests. When embedding the script, check the host page's own content policy and file-handling code.
