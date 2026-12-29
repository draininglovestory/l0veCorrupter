import random
from pathlib import Path

def corrupt(src, dst, skip=100,end=0, count=50):
    with open(src, "rb") as f:
        data = bytearray(f.read())
    for i in range(count):
        data[random.randrange(skip,len(data)) - end] = random.randrange(256)
    with open(dst,"wb") as f:
        f.write(data)
    return dst

def corrupt2(src, dst, skip=100,blocks=50,size=100):
    with open(src, "rb") as f:
        data = bytearray(f.read())
    for _ in range(blocks):
        start = random.randrange(skip, len(data) - size)
        val = random.randrange(256)
        for j in range(size):
            data[start + j] = val
    with open(dst, "wb") as f:
        f.write(data)
    return dst

def corrupt_image(src, dst, skip=100,end=0, count=50):
    with open(src, "rb") as f:
        data = bytearray(f.read())
    for i in range(count):
        d = random.randrange(skip,len(data)-2-end) - end
        if data[d] != 0xFF and data[d-1] != 0xFF:
            data[d] = random.randrange(255)
    with open(dst,"wb") as f:
        f.write(data)
    return dst

def corrupt_audio(src, dst, skip=100,end=0, count=50):
    with open(src, "rb") as f:
        data = bytearray(f.read())
    for i in range(skip,len(data) - end):
        data[i] ^= 0x55
        for _ in range(count):
            data[i] ^= 1 << random.randrange(8)
    with open(dst,"wb") as f:
        f.write(data)
    return dst

def corrupt_audio2(src, dst, skip=100,blocks=50,size=100):
    with open(src, "rb") as f:
        data = bytearray(f.read())
    size = size // 4 * 4
    for _ in range(blocks):
        a = random.randrange(skip, len(data) - size, 4)
        b = random.randrange(skip, len(data) - size, 4)
        p = random.randrange(skip, len(data) - size, 4)
        data[a:a+size] = data[b:b+size]
        data[p:p] = data[p:p+size]
    with open(dst, "wb") as f:
        f.write(data)
    return dst

def start_corruption(src,dst,end,mode,count=50,blocks=50):
    data = []
    ext = str(Path(src).suffix[1:]).lower()
    if ext in ["avi","wav","jpg"]:
        with open(src,"rb") as f:
            data = bytearray(f.read())
    defaults = {
        "bmp": 25,
        "wav": data.find(b"data") + 8,
        "avi": data.find(b"movi") + 4 if data != [] else 0,
        "jpg": data.find(b"\xff\xda") + 2 if data != [] else 0,
    }
    if mode == 0:
        if ext == "jpg":
            return corrupt_image(src,dst,skip=defaults[ext]+2+int.from_bytes(data[defaults[ext]+2:defaults[ext]+4], "big"),end=end,count=count)
        if ext == "wav":
            return corrupt_audio(src,dst,skip=defaults[ext],end=end,count=count)
        return corrupt(src,dst,skip=defaults[ext],end=end,count=count)
    if mode == 1:
        if ext == "wav":
            return corrupt_audio2(src,dst,skip=defaults[ext],blocks=blocks,size=count)
        return corrupt2(src,dst,skip=defaults[ext],blocks=blocks,size=count)
