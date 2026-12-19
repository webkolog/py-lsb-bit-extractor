from pathlib import Path
import runpy
from PIL import Image


def test_extracts_first_eight_lsb_bits(tmp_path, monkeypatch, capsys):
    img = Image.new("RGB", (8, 1), (0, 0, 0))
    pattern = [1, 0, 1, 1, 0, 0, 1, 0]
    pixels = [(250 + bit, 100, 150) for bit in pattern]
    img.putdata(pixels)

    img_path = tmp_path / "bird.jpeg"
    img.save(img_path, format="PNG")  # lossless check for exact LSB verification

    script_path = Path(__file__).resolve().parent.parent / "py-lsb-bit-extractor.py"
    monkeypatch.chdir(tmp_path)

    runpy.run_path(str(script_path), run_name="__main__")
    captured = capsys.readouterr()

    assert "Hidden bits: 10110010" in captured.out
