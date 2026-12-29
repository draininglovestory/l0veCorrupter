import shutil
import subprocess
from PIL import Image
from pathlib import Path
import sys
import os

def get_path(file):
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return str(base/file)

def get_ffmpeg():
    bin_ffmpeg = get_path("bin/ffmpeg.exe")
    if os.path.isfile(bin_ffmpeg):
        return bin_ffmpeg
    else:
        return shutil.which("ffmpeg")

def check_ffmpeg():
    return get_ffmpeg() is not None

def ffmpeg(src,dst):
    subprocess.run([get_ffmpeg(), "-y", "-hide_banner", "-loglevel", "quiet", "-i", str(src), str(dst)], check = True,stdout=subprocess.DEVNULL,creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))

def convert_to_bmp(file):
    with Image.open(file) as f:
        output_path = str(Path(file).parent / f"p_{Path(file).stem}.bmp")
        f.save(output_path)
        return str(output_path)

def convert_to_png(file):
    with Image.open(file) as f:
        output_path = Path(file).with_suffix(".png")
        f.save(output_path)
        return str(output_path)

def convert_to_jpg(file):
    with Image.open(file) as f:
        output_path = str(Path(file).parent / f"p_{Path(file).stem}.jpg")
        f.save(output_path)
        return str(output_path)

def convert_to_wav(file):
    if check_ffmpeg():
        output_path = str(Path(file).parent / f"a_{Path(file).stem}.wav")
        ffmpeg(file, output_path)
        return str(output_path)
    else:
        return None
    
def convert_to_mp3(file):
    if check_ffmpeg():
        output_path = Path(file).with_suffix(".mp3")
        ffmpeg(file, output_path)
        return str(output_path)
    else:
        return None

def convert_to_ogg(file):
    if check_ffmpeg():
        output_path = Path(file).with_suffix(".ogg")
        ffmpeg(file, output_path)
        return str(output_path)
    else:
        return None

def convert_to_avi(file):
    if check_ffmpeg():
        output_path = str(Path(file).parent / f"v_{Path(file).stem}.avi")
        ffmpeg(file, output_path)
        return str(output_path)
    else:
        return None
    
def convert_to_mp4(file):
    if check_ffmpeg():
        output_path = Path(file).with_suffix(".mp4")
        ffmpeg(file, output_path)
        return str(output_path)
    else:
        return None