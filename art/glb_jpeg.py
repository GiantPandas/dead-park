#!/usr/bin/env python3
"""Repack a .glb so its embedded textures are JPEG instead of PNG.

ORC BLOOD's glb loader accepts PNG and JPEG structurally, but its Libpng
decode path fails on these exported character textures while the JPEG path
works (the engine's own orc-make output is JPEG). These character textures
are fully opaque, so converting RGBA->JPEG loses nothing.

Rebuilds the binary buffer with 4-byte-aligned bufferViews, swaps image
bufferView payloads to JPEG, updates mimeType + buffers[0].byteLength, and
rewrites the glb. Mesh/accessor data is copied through untouched.

Usage: python3 glb_jpeg.py IN.glb OUT.glb [quality]
"""
import struct, json, io, sys
from PIL import Image


def convert(src_path, dst_path, quality=92):
    d = open(src_path, "rb").read()
    if d[:4] != b"glTF":
        raise SystemExit(f"{src_path}: not a glb")
    off = 12
    js = None
    bin_data = None
    while off < len(d):
        clen, ctype = struct.unpack("<I4s", d[off:off + 8])
        cdata = d[off + 8:off + 8 + clen]
        if ctype == b"JSON":
            js = json.loads(cdata)
        elif ctype == b"BIN\0":
            bin_data = cdata
        off += 8 + clen
    if js is None or bin_data is None:
        raise SystemExit(f"{src_path}: missing JSON or BIN chunk")

    img_bvs = {img["bufferView"] for img in js.get("images", []) if img.get("bufferView") is not None}
    # snapshot old bufferView payloads before we rewrite offsets
    old = [bin_data[bv.get("byteOffset", 0): bv.get("byteOffset", 0) + bv["byteLength"]] for bv in js["bufferViews"]]

    new_bin = bytearray()
    converted = 0
    for i, bv in enumerate(js["bufferViews"]):
        while len(new_bin) % 4:
            new_bin.append(0)
        bv["byteOffset"] = len(new_bin)
        if i in img_bvs:
            im = Image.open(io.BytesIO(old[i]))
            im.load()
            if im.mode == "RGBA":
                # fully-opaque alpha -> drop to RGB (JPEG has no alpha anyway)
                im = im.convert("RGB")
            elif im.mode != "RGB":
                im = im.convert("RGB")
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=quality)
            data = buf.getvalue()
            bv.pop("byteStride", None)
            converted += 1
        else:
            data = old[i]
        new_bin += data
        bv["byteLength"] = len(data)

    for img in js.get("images", []):
        img["mimeType"] = "image/jpeg"
    if js.get("buffers"):
        js["buffers"][0]["byteLength"] = len(new_bin)

    js_str = json.dumps(js, separators=(",", ":"))
    while len(js_str) % 4:
        js_str += " "
    js_bytes = js_str.encode()
    while len(new_bin) % 4:
        new_bin.append(0)

    out = bytearray()
    out += struct.pack("<III", 0x46546C67, 2, 0)  # magic, version, length(patched)
    out += struct.pack("<I4s", len(js_bytes), b"JSON") + js_bytes
    out += struct.pack("<I4s", len(new_bin), b"BIN\0") + bytes(new_bin)
    struct.pack_into("<I", out, 8, len(out))
    open(dst_path, "wb").write(bytes(out))
    print(f"{dst_path}: {converted} image(s) -> JPEG q{quality}, {len(d)} -> {len(out)} bytes")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    q = int(sys.argv[3]) if len(sys.argv) > 3 else 92
    convert(sys.argv[1], sys.argv[2], q)