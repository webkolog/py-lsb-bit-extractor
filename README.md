# PY LSB Bit Extractor

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Pillow](https://img.shields.io/badge/Library-Pillow-green.svg)](https://pillow.readthedocs.io/)
[![Python Tests](https://github.com/webkolog/py-lsb-bit-extractor/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-lsb-bit-extractor/actions/workflows/python-tests.yml)
[![Latest Stable Version](https://img.shields.io/github/v/release/webkolog/py-lsb-bit-extractor?color=blue)](https://github.com/webkolog/py-lsb-bit-extractor/releases)

**Version:** 1.0

**Created Date:** 2026-12-19

**Last Updated:** 2026-12-19

**Compatibility:** Python 3.8+

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

---

**PY LSB Bit Extractor** is a lightweight Python utility that reads image pixel data using Pillow (`PIL`) and extracts the Least Significant Bit (LSB) from the red color channel (`p[0] & 1`) to examine potential hidden bits in steganography workflows.

## Installation

Install Pillow before running `py-lsb-bit-extractor.py`:

```bash
pip install Pillow

```

Save or clone `py-lsb-bit-extractor.py` into your working directory:

```bash
git clone https://github.com/webkolog/py-lsb-bit-extractor.git
cd py-lsb-bit-extractor

```

## Usage

### Basic Bit Extraction

Open an image, read pixel values, and extract the LSB from the first channel (`R`) across a slice of pixels:

```python
from PIL import Image

img = Image.open("bird.jpeg")
pixels = list(img.getdata())
bits = [p[0] & 1 for p in pixels[:8]]
msg = "".join(str(b) for b in bits)
print("Hidden bits:", msg)

```

* `Image.open("bird.jpeg")`: Loads the target image file.
* `img.getdata()`: Returns a pixel sequence (RGB or RGBA tuples depending on image mode).
* `p[0] & 1`: Masks the lowest bit of the red channel (`0` or `1`).
* `pixels[:8]`: Limits extraction to the first 8 pixels; adjust the slice to extract more bits.

### Extracting More Bits or Full Bytes

To inspect more bits (for example, 64 bits or 8-bit ASCII characters):

```python
from PIL import Image

img = Image.open("bird.jpeg").convert("RGB")
pixels = list(img.getdata())

# Extract first 64 bits from the Red channel
bits = [p[0] & 1 for p in pixels[:64]]
bit_string = "".join(str(b) for b in bits)
print("Hidden bits:", bit_string)

# Group bits into 8-bit chunks
bytes_list = [bit_string[i : i + 8] for i in range(0, len(bit_string), 8)]
print("Byte chunks:", bytes_list)

```

### Converting Extracted Bits to ASCII Text

```python
from PIL import Image

img = Image.open("bird.jpeg").convert("RGB")
pixels = list(img.getdata())

# Extract a multiple of 8 bits (e.g., 80 bits = 10 characters)
bits = [p[0] & 1 for p in pixels[:80]]
chars = []

for i in range(0, len(bits) - 7, 8):
    byte_str = "".join(str(b) for b in bits[i : i + 8])
    chars.append(chr(int(byte_str, 2)))

print("Decoded text:", "".join(chars))

```

## Steganography & Format Notes

* **Lossless vs. Lossy Formats:** JPEG (`bird.jpeg`) uses lossy compression, which alters pixel values and can overwrite LSBs. For reliable LSB steganography testing, lossless formats such as PNG are recommended.
* **Channel & Bit Order:** The base script reads the red channel (`p[0]`) in row-major order. Depending on how data was embedded, hidden payloads may use green (`p[1]`) or blue (`p[2]`) channels, multiple bit planes, or big-endian/little-endian bit ordering.

## Error Handling

Invalid file paths, missing files, or corrupted image data raise Pillow or Python exceptions such as `FileNotFoundError` or `PIL.UnidentifiedImageError`. Wrap file access in `try / except` blocks when processing untrusted or dynamic inputs:

```python
from PIL import Image, UnidentifiedImageError

try:
    img = Image.open("bird.jpeg")
    pixels = list(img.getdata())
    bits = [p[0] & 1 for p in pixels[:8]]
    print("Hidden bits:", "".join(str(b) for b in bits))
except (FileNotFoundError, UnidentifiedImageError) as exc:
    print(f"Failed to read image: {exc}")

```

## Dependencies

* **Python 3.8+**
* **Pillow (`PIL`)** (`pip install Pillow`)

## License

This **PY LSB Bit Extractor** project is open-source software licensed under the [MIT license](https://mit-license.org/).

```text
MIT License

Copyright (c) 2026 Ali Candan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
SOFTWARE.

```

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, please `feel free to open an issue or submit a pull request on the GitHub repository.`

## Support

For any questions or support regarding **PY LSB Bit Extractor**, you can refer to the project's GitHub repository or contact the author.
