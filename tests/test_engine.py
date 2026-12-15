"""Engine and pipeline self-checks (run: .venv python -m pytest tests -q, or directly)."""

import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import models, pipeline  # noqa: E402
from app.engine import Engine  # noqa: E402


def _gradient(w=96, h=64):
    y, x = np.mgrid[0:h, 0:w]
    arr = np.stack([
        (x / w * 255).astype(np.uint8),
        (y / h * 255).astype(np.uint8),
        ((x + y) / (w + h) * 255).astype(np.uint8),
    ], axis=-1)
    return Image.fromarray(arr, "RGB")


def test_engine_cpu(tmp_path=None):
    m = models.by_id("realesrgan-x4plus")
    path = models.onnx_path(m)
    if not path.exists():
        print("SKIP: model not downloaded")
        return
    eng = Engine(str(path), out_scale=4, backend="cpu", tile=32, margin=8)
    eng.load()
    progress_events = []
    out = eng.enhance(
        _gradient(), 4,
        progress=lambda done, total: progress_events.append((done, total)))
    assert out.size == (384, 256)
    assert progress_events[0][0] == 0
    assert progress_events[-1][0] == progress_events[-1][1]
    arr = np.asarray(out)
    assert arr.shape == (256, 384, 3)
    # A real enhancement must differ from a plain nearest/box upscale.
    plain = _gradient().resize((384, 256), Image.LANCZOS)
    diff = np.abs(arr.astype(int) - np.asarray(plain).astype(int)).mean()
    assert diff > 1.0, f"output looks like a plain resize, diff={diff:.2f}"


def test_strength_zero_equals_plain_upscale():
    m = models.by_id("realesrgan-x4plus")
    path = models.onnx_path(m)
    if not path.exists():
        print("SKIP: model not downloaded")
        return
    src = _gradient()
    eng = Engine(str(path), out_scale=4, backend="cpu", tile=32, margin=8, strength=0.0)
    eng.load()
    out = eng.enhance(src, 4)
    plain = np.asarray(src.resize((384, 256), Image.LANCZOS))
    assert np.abs(np.asarray(out).astype(int) - plain.astype(int)).max() <= 1


def test_all_target_scales_for_native_engine_scales():
    src = _gradient(18, 12)
    for native_scale in (1, 2, 4):
        eng = Engine("unused.onnx", out_scale=native_scale)

        def fake_run(arr, progress, cancel):
            return np.repeat(np.repeat(arr, native_scale, axis=0),
                             native_scale, axis=1)

        eng._run = fake_run
        for target_scale in (1, 2, 3, 4):
            out = eng.enhance(src, target_scale)
            assert out.size == (src.width * target_scale,
                                src.height * target_scale), (
                                    native_scale, target_scale, out.size)
            assert out.width >= src.width and out.height >= src.height


def test_output_never_overwrites(tmp_path):
    src = tmp_path / "a.png"
    _gradient(16, 16).save(src)
    first = pipeline.output_path(src, tmp_path, "png")
    first.write_bytes(b"x")
    second = pipeline.output_path(src, tmp_path, "png")
    assert first.name == "a_vero.png"
    assert second.name == "a_vero_2.png"


def test_rgba_can_save_as_jpeg(tmp_path):
    out = tmp_path / "rgba.jpg"
    src = Image.new("RGBA", (12, 8), (30, 80, 140, 128))
    pipeline.save_image(src, None, None, out, "jpg")
    with Image.open(out) as saved:
        assert saved.mode == "RGB"
        assert saved.size == (12, 8)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        test_output_never_overwrites(Path(tmp))
        test_rgba_can_save_as_jpeg(Path(tmp))
        test_engine_cpu()
        test_strength_zero_equals_plain_upscale()
        test_all_target_scales_for_native_engine_scales()
        print("all ok")
