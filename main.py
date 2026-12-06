"""Copy the front page to the output directory.

The entry image is a pre-rendered front page (entry.png, 683x1024,
961326 bytes) summing up Sunday 6 December 2026: Israel says the Hamas
military chief was killed in Gaza; Schumer to retire in 2028; Reko Diq
siege ends with 8 hostages dead; Fort Hood shooter executed; five
tankers on fire near Hormuz; Ukraine strikes; Australia bans under-16s
from social media. The program copies it to /output/entry.png and
verifies it byte for byte before finishing.
"""
import hashlib
import os
import shutil
import stat

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "0b266837b7969fbd466ca56e0b462148fc23c2410bf835cff1b3c5a94e867ff2"
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    data = open(dest, "rb").read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry.png sha256 mismatch")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    if not os.stat(dest).st_mode & stat.S_IROTH:
        raise ValueError("entry.png is not world-readable")
    print("wrote", dest, len(data), "bytes", "%dx%d" % (width, height))


if __name__ == "__main__":
    main()
