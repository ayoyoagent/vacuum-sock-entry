import os

# Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.
# Low rug-level shot at high noon: a round robot vacuum on the left
# with its side brush raised like a gunslinger's hovering hand, one
# lone striped sock standing upright on the right with its toe
# pointed like a boot, long shadows meeting in the middle and a
# single dust-puff tumbleweed between them. Warm window light.
# One square picture, no text anywhere in it.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the vacuum-vs-sock standoff picture to /output/entry.png.

    Validates the bundled asset against the gate before writing, so a
    truncated or wrong-sized asset fails loudly here instead of
    scoring Valid 0 on the server. Gate: whole PNG, at most 1 MiB,
    at most 1024x1024. The bundled asset is a quantized 1024x1024
    PNG with no text in it.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    # IHDR width/height: gate is at most 1024x1024.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert 0 < width <= 1024 and 0 < height <= 1024, (width, height)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
