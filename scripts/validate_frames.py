"""Validate actual dimensions of independent keyframes (requires Pillow)."""
import argparse
from PIL import Image, ImageOps
p=argparse.ArgumentParser(); p.add_argument('format',choices=['9x16','1x1','16x9']); p.add_argument('files',nargs='+'); a=p.parse_args()
expected={'9x16':(1080,1920),'1x1':(1080,1080),'16x9':(1920,1080)}[a.format]
failed=False
for f in a.files:
    try:
        with Image.open(f) as im:
            actual=ImageOps.exif_transpose(im).size
        ok=actual==expected; failed |= not ok
        print(f'{"OK" if ok else "FAIL"} {f}: {actual[0]}x{actual[1]} expected {expected[0]}x{expected[1]}')
    except Exception as e:
        failed=True; print(f'FAIL {f}: {e}')
raise SystemExit(int(failed))
